from finclaw_sdk import FinclawClient

client = FinclawClient(
    base_url="http://103.219.92.158:37788",
    api_key="fk_kq-YDbN7-JtL4NzqDUkkEW8wXeaHtoCC",
)
try:
    result = client.single_stock_analysis(thscode="600519.SH")
    result = client.industry_news_viewpoints(query="黄金行业如何")
    print(result)
finally:
    client.close()
