from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import pandas as pd
import time
from datetime import datetime
import re


excelPath = "/Users/shanzhongxu/Downloads/data/"

def scrape_to_excel_with_click(url, table_id, click_element_id, excel_file_name):
    try:
        options = Options()
        # options.add_argument('--headless')
        options.add_argument('blink-settings=imagesEnabled=false')
        driver = webdriver.Chrome(options=options)
        driver.get(url)

        end_date = datetime(2023, 1, 1)
        data = []

        while True:
            # 点击指定元素
            click_element = driver.find_element(By.ID, click_element_id)
            click_element.click()
            time.sleep(5)  # 根据需要调整等待时间

            # 获取点击后的页面源代码
            html_content = driver.page_source
            soup = BeautifulSoup(html_content, "html.parser")

            # 提取数据
            table = soup.find("table", {"id": table_id})
            if not table:
                print("在页面上未找到表格。")
                break

            new_data = []
            for row in table.find_all("tr")[1:]:
                cols = [ele.text.strip() for ele in row.find_all("td")]
                date, time_col, today_value, predict_value, prev_value, _ = cols
                new_data.append([date, time_col, today_value, predict_value,prev_value])

            # 更新data并检查最新的日期
            data = new_data

            # 示例日期字符串
            date_str = data[-1][0]

            # 使用正则表达式提取日期部分
            match = re.search(r'(\d{4}年\d{1,2}月\d{1,2}日)', date_str)
            if match:
                cleaned_date_str = match.group(1)
                # 将提取的日期字符串转换为datetime对象
                last_date = datetime.strptime(cleaned_date_str, '%Y年%m月%d日')
            else:
                print("无法解析日期")
                break
            # print(f"---- {last_date}---{end_date}")
            if last_date < end_date:
                print(
                    'break'
                )
                break

        # 转换为DataFrame并写入Excel
        df = pd.DataFrame(data, columns=['Date', 'Time', 'Today\'s Value', 'Predict Value','Previous Value'])
        df.to_excel(excelPath + excel_file_name, index=False)
        print(f"数据已成功写入 {excel_file_name}。")
        driver.quit()

    except Exception as e:
        print(f"发生错误: {e}")
        driver.quit()

"""
美国3个月期国债拍卖
https://cn.investing.com/economic-calendar/3-month-bill-auction-568
"""
def monthBillAuction3():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/3-month-bill-auction-568",
                           "eventHistoryTable568",
                           "showMoreHistory568",
                           "美国3个月期国债拍卖.xlsx")
"""
美国6个月期国库券拍卖利率
https://cn.investing.com/economic-calendar/6-month-bill-auction-679
"""
def monthBillAuction6():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/6-month-bill-auction-679",
                           "eventHistoryTable679",
                           "showMoreHistory679",
                           "美国6个月期国库券拍卖利率.xlsx")

"""
美国费城联储制造业指数
https://cn.investing.com/economic-calendar/philadelphia-fed-manufacturing-index-236
"""
def philadelphiafedmanufacturingindex():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/philadelphia-fed-manufacturing-index-236",
                               "eventHistoryTable236",
                               "showMoreHistory236",
                               "美国费城联储制造业指数.xlsx")
"""
美国劳工流动调查报告(JOLTS)职位空缺
https://cn.investing.com/economic-calendar/jolts-job-openings-1057
"""
def i1057():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/jolts-job-openings-1057",
                               "eventHistoryTable1057",
                               "showMoreHistory1057",
                               "美国劳工流动调查报告(JOLTS)职位空缺.xlsx")

"""
美国劳动参与率
https://cn.investing.com/economic-calendar/participation-rate-1581
"""
def i1581():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/participation-rate-1581",
                               "eventHistoryTable1581",
                               "showMoreHistory1581",
                               "美国劳动参与率.xlsx")
"""
美国芝加哥PMI
https://cn.investing.com/economic-calendar/chicago-pmi-38
"""
def i38():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/chicago-pmi-38",
                               "eventHistoryTable38",
                               "showMoreHistory38",
                               "美国芝加哥PMI.xlsx")

"""
美国政府预算
https://cn.investing.com/economic-calendar/federal-budget-balance-369
"""
def i369():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/federal-budget-balance-369",
                               "eventHistoryTable369",
                               "showMoreHistory369",
                               "美国政府预算.xlsx")

"""
美国10年期国债拍卖
https://cn.investing.com/economic-calendar/10-year-note-auction-571
"""
def i571():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/10-year-note-auction-571",
                               "eventHistoryTable571",
                               "showMoreHistory571",
                               "美国10年期国债拍卖.xlsx")

"""
美国平均时薪年率
https://cn.investing.com/economic-calendar/average-hourly-earnings-1777
"""
def i1777():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/average-hourly-earnings-1777",
                               "eventHistoryTable1777",
                               "showMoreHistory1777",
                               "美国平均时薪年率.xlsx")
"""
美国新屋开工年率月率
https://cn.investing.com/economic-calendar/housing-starts-898
"""
def i898():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/housing-starts-898",
                               "eventHistoryTable898",
                               "showMoreHistory898",
                               "美国新屋开工年率月率.xlsx")

"""
美国纽约联储制造业指数
https://cn.investing.com/economic-calendar/ny-empire-state-manufacturing-index-323
"""
def i323():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ny-empire-state-manufacturing-index-323",
                               "eventHistoryTable323",
                               "showMoreHistory323",
                               "美国纽约联储制造业指数.xlsx")

"""
美国当周贝克休斯总钻井总数(口)
https://cn.investing.com/economic-calendar/u.s.-baker-hughes-total-rig-count-1810
"""
def i1810():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/u.s.-baker-hughes-total-rig-count-1810",
                               "eventHistoryTable1810",
                               "showMoreHistory1810",
                               "美国当周贝克休斯总钻井总数.xlsx")

"""
美国供应管理协会(ISM)制造业就业指数
https://cn.investing.com/economic-calendar/ism-manufacturing-employment-1046
"""
def i1046():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ism-manufacturing-employment-1046",
                               "eventHistoryTable1046",
                               "showMoreHistory1046",
                               "美国供应管理协会(ISM)制造业就业指数.xlsx")
"""
美国私营企业非农就业人数变动
https://cn.investing.com/economic-calendar/private-nonfarm-payrolls-528
"""
def i528():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/private-nonfarm-payrolls-528",
                               "eventHistoryTable528",
                               "showMoreHistory528",
                               "美国私营企业非农就业人数变动.xlsx")

"""
美国密歇根大学消费者预期指数
https://cn.investing.com/economic-calendar/michigan-consumer-expectations-900
"""
def i900():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/michigan-consumer-expectations-900",
                               "eventHistoryTable900",
                               "showMoreHistory900",
                               "美国密歇根大学消费者预期指数.xlsx")

"""
美国国际资本流动报告(TIC)长期资本净流入
https://cn.investing.com/economic-calendar/tic-net-long-term-transactions-283
"""
def i283():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/tic-net-long-term-transactions-283",
                               "eventHistoryTable283",
                               "showMoreHistory283",
                               "美国国际资本流动报告(TIC)长期资本净流入.xlsx")
"""
美国供应管理协会(ISM)非制造业就业指数
https://cn.investing.com/economic-calendar/ism-non-manufacturing-employment-1048
"""
def i1048():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ism-non-manufacturing-employment-1048",
                               "eventHistoryTable1048",
                               "showMoreHistory1048",
                               "美国供应管理协会(ISM)非制造业就业指数.xlsx")
"""
美国U6失业率
https://cn.investing.com/economic-calendar/u6-unemployment-rate-1670
"""
def i1670():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ism-non-manufacturing-employment-1670",
                               "eventHistoryTable1670",
                               "showMoreHistory1670",
                               "美国U6失业率.xlsx")

"""
美国卡车销量(辆)
https://cn.investing.com/economic-calendar/all-truck-sales-1437
"""
def i1437():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/all-truck-sales-1437",
                               "eventHistoryTable1437",
                               "showMoreHistory1437",
                               "美国卡车销量.xlsx")

"""
美国产能利用率
https://cn.investing.com/economic-calendar/capacity-utilization-rate-31
"""
def i31():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/capacity-utilization-rate-31",
                               "eventHistoryTable31",
                               "showMoreHistory31",
                               "美国产能利用率.xlsx")

"""
美国汽车销售
https://cn.investing.com/economic-calendar/all-car-sales-886
"""
def i886():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/all-car-sales-886",
                               "eventHistoryTable886",
                               "showMoreHistory886",
                               "美国汽车销售.xlsx")

"""
美国消费信贷
https://cn.investing.com/economic-calendar/consumer-credit-52
"""
def i52():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/consumer-credit-52",
                               "eventHistoryTable52",
                               "showMoreHistory52",
                               "美国消费信贷.xlsx")

"""
美国外资净买入美国公债
https://cn.investing.com/economic-calendar/foreign-buying,-t-bonds-654
"""
def i654():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/foreign-buying,-t-bonds-654",
                               "eventHistoryTable654",
                               "showMoreHistory654",
                               "美国外资净买入美国公债.xlsx")

"""
美国国际资本净流入
https://cn.investing.com/economic-calendar/overall-net-capital-flow-663
"""
def i663():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/overall-net-capital-flow-663",
                               "eventHistoryTable663",
                               "showMoreHistory663",
                               "美国国际资本净流入.xlsx")
"""
美国四周期国债拍卖
https://cn.investing.com/economic-calendar/4-week-bill-auction-567
"""
def i567():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/4-week-bill-auction-567",
                               "eventHistoryTable567",
                               "showMoreHistory567",
                               "美国四周期国债拍卖.xlsx")

"""
美国2年期国债拍卖
https://cn.investing.com/economic-calendar/2-year-note-auction-569
"""
def i569():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/2-year-note-auction-569",
                               "eventHistoryTable569",
                               "showMoreHistory569",
                               "美国2年期国债拍卖.xlsx")


"""
美国5年期国债拍卖
https://cn.investing.com/economic-calendar/5-year-note-auction-570
"""
def i570():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/5-year-note-auction-570",
                               "eventHistoryTable570",
                               "showMoreHistory570",
                               "美国5年期国债拍卖.xlsx")
"""
美国30年期国债拍卖
https://cn.investing.com/economic-calendar/30-year-bond-auction-572
"""
def i572():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/30-year-bond-auction-572",
                               "eventHistoryTable572",
                               "showMoreHistory572",
                               "美国30年期国债拍卖.xlsx")

"""
美国营建支出月率
https://cn.investing.com/economic-calendar/construction-spending-45
"""
def i45():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/construction-spending-45",
                               "eventHistoryTable45",
                               "showMoreHistory45",
                               "美国营建支出月率.xlsx")

"""
美国平均每周工时
https://cn.investing.com/economic-calendar/average-weekly-hours-379
"""
def i379():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/average-weekly-hours-379",
                               "eventHistoryTable379",
                               "showMoreHistory379",
                               "美国平均每周工时.xlsx")

"""
美国FHFA房价指数年率
https://cn.investing.com/economic-calendar/house-price-index-897
"""
def i897():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/house-price-index-897",
                               "eventHistoryTable897",
                               "showMoreHistory897",
                               "美国FHFA房价指数年率.xlsx")

"""
美国EIA天然气库存
https://cn.investing.com/economic-calendar/natural-gas-storage-386
"""
def i386():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/natural-gas-storage-386",
                               "eventHistoryTable386",
                               "showMoreHistory386",
                               "美国EIA天然气库存.xlsx")

"""
美国EIA汽油库存
https://cn.investing.com/economic-calendar/gasoline-inventories-485
"""
def i485():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/gasoline-inventories-485",
                               "eventHistoryTable485",
                               "showMoreHistory485",
                               "美国EIA汽油库存.xlsx")

"""
美国续请失业金人数
https://cn.investing.com/economic-calendar/continuing-jobless-claims-522
"""
def i522():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/continuing-jobless-claims-522",
                               "eventHistoryTable522",
                               "showMoreHistory522",
                               "美国续请失业金人数.xlsx")

"""
美国制造业产出月率
https://cn.investing.com/economic-calendar/manufacturing-output-1307
"""
def i1307():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/manufacturing-output-1307",
                               "eventHistoryTable1307",
                               "showMoreHistory1307",
                               "美国制造业产出月率.xlsx")

"""
美国零售业预期月率
https://cn.investing.com/economic-calendar/retail-control-1506
"""
def i1307():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/retail-control-1506",
                               "eventHistoryTable1506",
                               "showMoreHistory1506",
                               "美国零售业预期月率.xlsx")

"""
美国政府就业人数(人)
https://cn.investing.com/economic-calendar/government-payrolls-1579
"""
def i1579():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/retail-control-1579",
                               "eventHistoryTable1579",
                               "showMoreHistory1579",
                               "美国政府就业人数.xlsx")

"""
美国出口物价指数年率
https://cn.investing.com/economic-calendar/export-price-index-1748
"""
def i1748():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/export-price-index-1748",
                               "eventHistoryTable1748",
                               "showMoreHistory1748",
                               "美国出口物价指数年率.xlsx")


"""
美国最终销售年化季率
https://cn.investing.com/economic-calendar/gdp-sales-1468
"""
def i1468():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/gdp-sales-1468",
                               "eventHistoryTable1468",
                               "showMoreHistory1468",
                               "美国最终销售年化季率.xlsx")

"""
美国IBD/TIPP经济乐观指数
https://cn.investing.com/economic-calendar/ibd-tipp-economic-optimism-325
"""
def i325():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ibd-tipp-economic-optimism-325",
                               "eventHistoryTable325",
                               "showMoreHistory325",
                               "美国IBD/TIPP经济乐观指数.xlsx")


"""
美国进口物价指数年率
https://cn.investing.com/economic-calendar/import-price-index-1747
"""
def i747():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/import-price-index-1747",
                               "eventHistoryTable1747",
                               "showMoreHistory1747",
                               "美国进口物价指数年率.xlsx")
"""
美国批发贸易销售月率
https://cn.investing.com/economic-calendar/wholesale-trade-sales-1765
"""
def i765():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/wholesale-trade-sales-1765",
                               "eventHistoryTable1765",
                               "showMoreHistory1765",
                               "美国批发贸易销售月率.xlsx")

"""
美国实际个人收入月率
https://cn.investing.com/economic-calendar/real-earnings-890
"""
def i890():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/real-earnings-890",
                               "eventHistoryTable890",
                               "showMoreHistory890",
                               "美国实际个人收入月率.xlsx")

"""
美国扣除国防耐用品订单月率
https://cn.investing.com/economic-calendar/durables-excluding-defense-1446
"""
def i890():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/durables-excluding-defense-1446",
                               "eventHistoryTable1446",
                               "showMoreHistory1446",
                               "美国扣除国防耐用品订单月率.xlsx")

"""
美国52周期国库券拍卖利率
https://cn.investing.com/economic-calendar/52-week-bill-auction-680
"""
def i680():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/52-week-bill-auction-680",
                               "eventHistoryTable680",
                               "showMoreHistory680",
                               "美国52周期国库券拍卖利率.xlsx")

"""
美国3年期国债拍卖利率
https://cn.investing.com/economic-calendar/3-year-note-auction-681
"""
def i681():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/3-year-note-auction-681",
                               "eventHistoryTable681",
                               "showMoreHistory681",
                               "美国3年期国债拍卖利率.xlsx")



"""
美国7年期国债拍卖利率
https://cn.investing.com/economic-calendar/7-year-note-auction-682
"""
def i682():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/7-year-note-auction-682",
                               "eventHistoryTable682",
                               "showMoreHistory682",
                               "美国7年期国债拍卖利率.xlsx")

"""
美国8周期国库券拍卖利率
https://cn.investing.com/economic-calendar/8-week-bill-auction-1801
"""
def i1801():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/8-week-bill-auction-1801",
                               "eventHistoryTable1801",
                               "showMoreHistory1801",
                               "美国8周期国库券拍卖利率.xlsx")


"""
美国芝加哥联储全国活动指数
https://cn.investing.com/economic-calendar/chicago-fed-national-activity-523
"""
def i1801():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/chicago-fed-national-activity-523",
                               "eventHistoryTable523",
                               "showMoreHistory523",
                               "美国芝加哥联储全国活动指数.xlsx")


"""
美国当周EIA汽油产量变动(桶)
https://cn.investing.com/economic-calendar/eia-weekly-gasoline-production-1661
"""
def i1661():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/eia-weekly-gasoline-production-1661",
                               "eventHistoryTable1661",
                               "showMoreHistory1661",
                               "美国当周EIA汽油产量变动.xlsx")



"""
美国ISM制造业物价支付指数
https://cn.investing.com/economic-calendar/ism-manufacturing-prices-174
"""
def i174():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ism-manufacturing-prices-174",
                               "eventHistoryTable174",
                               "showMoreHistory174",
                               "美国ISM制造业物价支付指数.xlsx")


"""
美国里士满联储制造业指数
https://cn.investing.com/economic-calendar/richmond-manufacturing-index-263
"""
def i263():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/richmond-manufacturing-index-263",
                               "eventHistoryTable263",
                               "showMoreHistory263",
                               "美国里士满联储制造业指数.xlsx")


"""
美国密歇根大学现况指数
https://cn.investing.com/economic-calendar/michigan-current-conditions-901
"""
def i901():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/michigan-current-conditions-901",
                               "eventHistoryTable901",
                               "showMoreHistory901",
                               "美国密歇根大学现况指数.xlsx")

"""
美国挑战者企业裁员年率
https://cn.investing.com/economic-calendar/challenger-job-cuts-333
"""
def i333():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/challenger-job-cuts-333",
                               "eventHistoryTable333",
                               "showMoreHistory333",
                               "美国挑战者企业裁员年率.xlsx")

"""
美国当周EIA原油进口变动(桶)
https://cn.investing.com/economic-calendar/eia-weekly-crude-imports-1658
"""
def i1658():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/eia-weekly-crude-imports-1658",
                               "eventHistoryTable1658",
                               "showMoreHistory1658",
                               "美国当周EIA原油进口变动.xlsx")


"""
美国当周EIA取暖油库存变动(桶)
https://cn.investing.com/economic-calendar/eia-weekly-heatoil-stock-1659
"""
def i1659():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/eia-weekly-heatoil-stock-1659",
                               "eventHistoryTable1659",
                               "showMoreHistory1659",
                               "美国当周EIA取暖油库存变动.xlsx")


"""
美国当周EIA精炼油产量变动(桶)
https://cn.investing.com/economic-calendar/eia-weekly-distillate-fuel-production-1660
"""
def i1660():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/eia-weekly-distillate-fuel-production-1660",
                               "eventHistoryTable1660",
                               "showMoreHistory1660",
                               "美国当周EIA精炼油产量变动.xlsx")


"""
美国实际个人消费支出月率
https://cn.investing.com/economic-calendar/real-personal-consumption-895
"""
def i895():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/real-personal-consumption-895",
                               "eventHistoryTable895",
                               "showMoreHistory895",
                               "美国实际个人消费支出月率.xlsx")

"""
美国费城联储商业情况指数
https://cn.investing.com/economic-calendar/philly-fed-business-conditions-907
"""
def i907():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/philly-fed-business-conditions-907",
                               "eventHistoryTable907",
                               "showMoreHistory907",
                               "美国费城联储商业情况指数.xlsx")

"""
美国费城联储资本支出前景指数
https://cn.investing.com/economic-calendar/philly-fed-capex-index-1501
"""
def i1501():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/philly-fed-capex-index-1501",
                               "eventHistoryTable1501",
                               "showMoreHistory1501",
                               "美国费城联储资本支出前景指数.xlsx")

"""
美国费城联储制造业新订单指数
https://cn.investing.com/economic-calendar/philly-fed-new-orders-1502
"""
def i1502():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/philly-fed-new-orders-1502",
                               "eventHistoryTable1502",
                               "showMoreHistory1502",
                               "美国费城联储制造业新订单指数.xlsx")


"""
美国MBA抵押贷款申请活动指数周环比
https://cn.investing.com/economic-calendar/mba-mortgage-applications-380
"""
def i380():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/mba-mortgage-applications-380",
                               "eventHistoryTable380",
                               "showMoreHistory380",
                               "美国MBA抵押贷款申请活动指数周环比.xlsx")



"""
美国达拉斯联储服务业收入指数
https://cn.investing.com/economic-calendar/dallas-fed-services-revenues-1444
"""
def i1444():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/dallas-fed-services-revenues-1444",
                               "eventHistoryTable1444",
                               "showMoreHistory1444",
                               "美国达拉斯联储服务业收入指数.xlsx")

"""
美国费城联储制造业物价支付指数
https://cn.investing.com/economic-calendar/philly-fed-prices-paid-1503
"""
def i1503():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/philly-fed-prices-paid-1503",
                               "eventHistoryTable1503",
                               "showMoreHistory1503",
                               "美国费城联储制造业物价支付指数.xlsx")

"""
美国除去天然气与汽车零售销售月率
https://cn.investing.com/economic-calendar/retail-sales-ex-gas-autos-1507
"""
def i1507():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/retail-sales-ex-gas-autos-1507",
                               "eventHistoryTable1507",
                               "showMoreHistory1507",
                               "美国除去天然气与汽车零售销售月率.xlsx")

"""
美国德克萨斯州服务业前景指数
https://cn.investing.com/economic-calendar/texas-services-sector-outlook-1519
"""
def i1519():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/texas-services-sector-outlook-1519",
                               "eventHistoryTable1519",
                               "showMoreHistory1519",
                               "美国德克萨斯州服务业前景指数.xlsx")

"""
美国密歇根大学5-10年期通胀率预期
https://cn.investing.com/economic-calendar/michigan-5-year-inflation-expectations-1568
"""
def i1568():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/michigan-5-year-inflation-expectations-1568",
                               "eventHistoryTable1568",
                               "showMoreHistory1568",
                               "美国密歇根大学5-10年期通胀率预期.xlsx")

"""
美国世界大型企业联合会就业趋势指数
https://cn.investing.com/economic-calendar/cb-employment-trends-index-660
"""
def i660():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/cb-employment-trends-index-660",
                               "eventHistoryTable660",
                               "showMoreHistory660",
                               "美国世界大型企业联合会就业趋势指数.xlsx")
"""
美国供应管理协会(ISM)非制造业物价指数
https://cn.investing.com/economic-calendar/ism-non-manufacturing-prices-1049
"""
def i1049():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ism-non-manufacturing-prices-1049",
                               "eventHistoryTable1049",
                               "showMoreHistory1049",
                               "美国供应管理协会(ISM)非制造业物价指数.xlsx")

"""
美国供应管理协会(ISM)非制造业新订单指数
https://cn.investing.com/economic-calendar/ism-non-manufacturing-new-orders-1050
"""
def i1050():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ism-non-manufacturing-new-orders-1050",
                               "eventHistoryTable1050",
                               "showMoreHistory1050",
                               "美国供应管理协会(ISM)非制造业新订单指数.xlsx")


"""
美国供应管理协会(ISM)非制造业商业活动指数
https://cn.investing.com/economic-calendar/ism-non-manufacturing-business-activity-1484
"""
def i1484():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/ism-non-manufacturing-business-activity-1484",
                               "eventHistoryTable1484",
                               "showMoreHistory1484",
                               "美国供应管理协会(ISM)非制造业商业活动指数.xlsx")


"""
美国抵押贷款银行协会(MBA)抵押贷款购买指数
https://cn.investing.com/economic-calendar/mba-purchase-index-1494
"""
def i1494():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/mba-purchase-index-1494",
                               "eventHistoryTable1494",
                               "showMoreHistory1494",
                               "美国抵押贷款银行协会(MBA)抵押贷款购买指数.xlsx")


"""
美国抵押贷款银行协会(MBA)30年期固定抵押贷款利率
https://cn.investing.com/economic-calendar/mba-30-year-mortgage-rate-1042
"""
def i1042():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/mba-30-year-mortgage-rate-1042",
                               "eventHistoryTable1042",
                               "showMoreHistory1042",
                               "美国抵押贷款银行协会(MBA)30年期固定抵押贷款利率.xlsx")



"""
美国抵押贷款银行协会(MBA)抵押贷款申请活动指数
https://cn.investing.com/economic-calendar/mortgage-market-index-1427
"""
def i1427():
    scrape_to_excel_with_click("https://cn.investing.com/economic-calendar/mortgage-market-index-1427",
                               "eventHistoryTable1427",
                               "showMoreHistory1427",
                               "美国抵押贷款银行协会(MBA)抵押贷款申请活动指数.xlsx")

if __name__ == '__main__':
    # scrape_to_excel_with_click
    monthBillAuction6()
