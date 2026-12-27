"""Build a reproducible executive dashboard preview from the project CSV files.

Run: pip install pandas matplotlib
     python build_dashboard_preview.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
sales = pd.read_csv(ROOT / "Sales.csv", parse_dates=["OrderDate"])
customers = pd.read_csv(ROOT / "Customers.csv")
products = pd.read_csv(ROOT / "Products.csv")
df = sales.merge(customers, on="CustomerID", how="left").merge(products, on="ProductID", how="left")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
orders = df["OrderID"].nunique()
margin = total_profit / total_sales if total_sales else 0
avg_order = total_sales / orders if orders else 0
avg_discount = df["Discount"].mean()

monthly = df.groupby(df["OrderDate"].dt.to_period("M")).agg(Sales=("Sales","sum"), Profit=("Profit","sum"))
region = df.groupby("Region")["Sales"].sum().sort_values()
category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
channel = df.groupby("SalesChannel")["Sales"].sum().sort_values(ascending=False)
segment = df.groupby("Segment")["Sales"].sum().sort_values()

bg, panel, ink, muted = "#F4EFE6", "#FFFCF7", "#33271F", "#83766A"
brown, gold, sage = "#79543B", "#C49A5A", "#8B9A82"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":ink,"axes.labelcolor":muted,"xtick.color":muted,"ytick.color":muted})
fig = plt.figure(figsize=(16,9), facecolor=bg)
gs = fig.add_gridspec(12,12,left=.045,right=.97,top=.91,bottom=.07,hspace=1,wspace=.8)
fig.text(.05,.955,"AURELIA MERCANTILE",fontsize=11,fontweight="bold",color=brown)
fig.text(.05,.91,"Executive business intelligence",fontsize=24,fontweight="bold",color=ink)
fig.text(.95,.935,"FY 2023 — 2025  •  INR",ha="right",fontsize=10,color=muted)

def kpi(ax,title,value,sub):
    ax.set_facecolor(panel); ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.text(.06,.78,title.upper(),transform=ax.transAxes,fontsize=8,color=muted,fontweight="bold")
    ax.text(.06,.38,value,transform=ax.transAxes,fontsize=19,color=ink,fontweight="bold")
    ax.text(.06,.12,sub,transform=ax.transAxes,fontsize=8,color=muted)
cards=[("Total sales",f"₹{total_sales/1e7:.2f} Cr",f"{len(df):,} transaction lines"),
       ("Total profit",f"₹{total_profit/1e7:.2f} Cr",f"{margin:.1%} profit margin"),
       ("Orders",f"{orders:,}","Distinct order IDs"),
       ("Avg. order value",f"₹{avg_order:,.0f}","Sales ÷ orders"),
       ("Avg. discount",f"{avg_discount:.2%}","Average line discount")]
for i,item in enumerate(cards): kpi(fig.add_subplot(gs[0:2,i*12//5:(i+1)*12//5]),*item)

ax=fig.add_subplot(gs[2:7,0:8]); ax.set_facecolor(panel)
x=range(len(monthly)); ax.plot(list(x),monthly.Sales.values/1e6,color=brown,lw=2.5,label="Sales")
ax.plot(list(x),monthly.Profit.values/1e6,color=gold,lw=2,label="Profit")
ax.fill_between(list(x),monthly.Sales.values/1e6,color=gold,alpha=.12)
ax.set_title("Monthly sales & profit trend",loc="left",fontsize=12,fontweight="bold")
ax.set_ylabel("₹ million"); ax.grid(axis="y",alpha=.18); ax.spines[["top","right","left"]].set_visible(False)
tickpos=list(range(0,len(monthly),6)); ax.set_xticks(tickpos,[str(monthly.index[i]) for i in tickpos],rotation=0)
ax.legend(frameon=False,ncol=2)

ax=fig.add_subplot(gs[2:7,8:12]); ax.set_facecolor(panel)
ax.barh(region.index,region.values/1e6,color=brown)
ax.set_title("Sales by region",loc="left",fontsize=12,fontweight="bold")
ax.set_xlabel("₹ million"); ax.grid(axis="x",alpha=.16); ax.spines[["top","right","left"]].set_visible(False)

ax=fig.add_subplot(gs[7:12,0:4]); ax.set_facecolor(panel)
wedges,_=ax.pie(category.values,startangle=90,counterclock=False,colors=[brown,gold,sage][:len(category)],wedgeprops=dict(width=.36,edgecolor=panel))
ax.text(0,.04,f"₹{total_sales/1e7:.2f} Cr",ha="center",fontsize=15,fontweight="bold")
ax.set_title("Category contribution",loc="left",fontsize=12,fontweight="bold")
ax.legend(wedges,[f"{k} · ₹{v/1e6:.1f}M" for k,v in category.items()],frameon=False,loc="lower center",bbox_to_anchor=(.5,-.15),fontsize=8)

ax=fig.add_subplot(gs[7:12,4:8]); ax.set_facecolor(panel)
ax.bar(channel.index,channel.values/1e6,color=[brown,gold,sage][:len(channel)])
ax.set_title("Sales by channel",loc="left",fontsize=12,fontweight="bold")
ax.set_ylabel("₹ million"); ax.grid(axis="y",alpha=.16); ax.spines[["top","right","left"]].set_visible(False)
ax.tick_params(axis="x",rotation=12)

ax=fig.add_subplot(gs[7:12,8:12]); ax.set_facecolor(panel)
ax.barh(segment.index,segment.values/1e6,color=[sage,gold,brown][:len(segment)])
ax.set_title("Sales by customer segment",loc="left",fontsize=12,fontweight="bold")
ax.set_xlabel("₹ million"); ax.grid(axis="x",alpha=.16); ax.spines[["top","right","left"]].set_visible(False)

fig.text(.05,.025,"DEMONSTRATION PROJECT • Synthetic portfolio data • Built from repository CSV files",fontsize=8,color=muted)
out=ROOT/"aurelia_powerbi_dashboard_preview.png"
fig.savefig(out,dpi=180,bbox_inches="tight",facecolor=bg)
print(f"Saved: {out}")
