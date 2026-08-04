import flet as ft
import json
import os
import flet_charts as fch
import calendar
from collections import defaultdict
from pathlib import Path
from datetime import datetime
from components import Attributes
from datetime import datetime, timedelta

class Functions:
    def __init__(
            self, ui_home: ft.Page,
            ui_income: ft.Page,
            ui_outcome: ft.Page,
            ui_statistik: ft.Page
        ):
        self.attrs = Attributes()
        self.baseDir = Path(__file__).parent
        self.ui = ui_home
        self.ui_income = ui_income
        self.ui_outcome = ui_outcome
        self.ui_statistik = ui_statistik
        self.c = 0
        self.nodes = {}
        self.btnEdits = {}
        self.btnDeletes = {}

    def make_files(self):
        if not os.path.exists(f"{self.baseDir}/{self.attrs.catatanFilename}"):
            with open(f"{self.baseDir}/{self.attrs.catatanFilename}", "wb") as f:
                data = {"data":[]}
                f.write(json.dumps(data).encode())
        if not os.path.exists(f"{self.baseDir}/{self.attrs.balanceFilename}"):
            with open(f"{self.baseDir}/{self.attrs.balanceFilename}", "wb") as f:
                data = {"data":{
                    "balance":0,
                    "data":[]
                }}
                f.write(json.dumps(data).encode())

    def reset_ui(self, e):
        self.ui.addBtn.rotate = 0
        self.ui.addItems.bottom = 12
        self.ui.addIncome.bottom = 12
        for (k, v), (k2, v2), (k3, v3) in zip(self.nodes.items(), self.btnEdits.items(), self.btnDeletes.items()):
            v.offset = ft.Offset(0, 0)
            v2.opacity = 0
            v2.disabled = True
            v3.opacity = 0
            v3.disabled = True
        self.attrs.btnClick = False
        self.ui.page.update()

    def btn_add(self, e):
        self.attrs.btnClick = not self.attrs.btnClick
        if self.attrs.btnClick:
            self.ui.addBtn.rotate = 4
            self.ui.addItems.bottom = 77
            self.ui.addIncome.bottom = 130
        else:
            self.ui.addBtn.rotate = 0
            self.ui.addItems.bottom = 12
            self.ui.addIncome.bottom = 12
        self.ui.page.update()

    def add_items(self, e):
        with open(f"{self.baseDir}/data/balance.json", "rb") as f:
            balance = json.loads(f.read())
            if balance["data"]["balance"] <= 0:
                self.ui.itemDisplay.open = False
                self.ui.incomeDisplay.open = True
                self.ui.page.show_dialog(self.ui.incomeDisplay)
            else:
                self.attrs.itemStatus = "add"
                self.ui.itemDisplay.open = True
                self.ui.itemDisplay.title.controls[0].value = "Add Item"
                self.ui.page.show_dialog(self.ui.itemDisplay)
        self.ui.addBtn.rotate = 0
        self.ui.addItems.bottom = 12
        self.ui.addIncome.bottom = 12
        self.ui.page.update()

    def close_display(self, e):
        self.ui.itemDisplay.content.controls[0].value = ""
        self.ui.itemDisplay.content.controls[1].value = "1"
        self.ui.itemDisplay.content.controls[2].value = ""
        self.ui.itemDisplay.actions.controls[1].bgcolor="#707070"
        self.ui.itemDisplay.actions.controls[1].disabled=True
        self.ui.itemDisplay.open = False
        self.attrs.btnClick = False
        self.ui.addBtn.rotate = 0
        self.ui.addItems.bottom = 12
        self.ui.addIncome.bottom = 12
        self.ui.page.update()

    def enable_confirm_btn(self, e):
        itemName = self.ui.itemDisplay.content.controls[0].value
        count = self.ui.itemDisplay.content.controls[1].value
        price = self.ui.itemDisplay.content.controls[2].value
        if itemName != "" and count != "" and price != "":
            self.ui.itemDisplay.actions.controls[1].disabled = False
            self.ui.itemDisplay.actions.controls[1].bgcolor = "#089b0f"
        else:
            self.ui.itemDisplay.actions.controls[1].disabled = True
            self.ui.itemDisplay.actions.controls[1].bgcolor = "#707070"
        self.ui.itemDisplay.actions.controls[1].update()

    def show_list_items(self):
        self.ui.shoppingList.controls = []

        with open(f"{self.baseDir}/data/catatan.json", "rb") as f:
            data = json.loads(f.read())
        with open(f"{self.baseDir}/data/balance.json", "rb") as f2:
            balance = json.loads(f2.read())
        
        outcome = 0

        self.ui.shoppingList.horizontal_alignment = ft.CrossAxisAlignment.STRETCH if not data["data"]\
        else ft.CrossAxisAlignment.START
        self.ui.shoppingList.alignment = ft.MainAxisAlignment.CENTER if not data["data"]\
        else ft.MainAxisAlignment.START
        if not data["data"]:
            self.ui.shoppingList.controls.insert(
                0, ft.Text("No Items", color="#949494", text_align="center", weight="bold"),
            )

        for dat in data["data"]:
            self.itemsContainer = ft.Container()
            self.itemsColumn = ft.Column()
            self.dateContainer = ft.Container()
            self.dateText = ft.Text()
            self.listItemsColumn = ft.Column()

            self.dateText.value = dat["date"]
            self.dateText.color = "#636363"
            self.dateContainer.content = self.dateText
            self.dateContainer.alignment = ft.alignment.Alignment.CENTER

            c = 0

            for item in dat["items"]:
                node = ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Text(item["itemName"], overflow=ft.TextOverflow.ELLIPSIS, expand=True,color="#000000", weight="bold"),
                            ft.Text(f'x{item["count"]}',color="#000000", expand=True, weight="bold"),
                            ft.Text(f"Rp{item['price']:,},00", color="#000000", weight="bold"),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    padding=12,
                    offset=ft.Offset(0, 0),
                    animate_offset=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                    expand=True
                )
                btnEdit = ft.IconButton(
                    icon=ft.Icons.EDIT,
                    icon_color=ft.Colors.BLUE,
                    opacity=0,
                    right=35,
                    disabled=True,
                    data=c,
                    animate_opacity=200,
                    on_click=self.edit_display
                )
                btnDelete = ft.IconButton(
                    icon=ft.Icons.DELETE,
                    icon_color=ft.Colors.RED,
                    opacity=0,
                    disabled=True,
                    right=5,
                    data=c,
                    animate_opacity=200,
                    on_click=self.delete_item_display
                )

                self.nodes[f"{dat['date']}_{c}"] = node
                self.btnEdits[f"{dat['date']}_{c}"] = btnEdit
                self.btnDeletes[f"{dat['date']}_{c}"] = btnDelete
                outcome += item["price"]

                self.listItemsColumn.controls.append(
                    ft.Container(
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                        content=ft.GestureDetector(
                            content=ft.Stack(
                                controls=[
                                    node,
                                    btnDelete,
                                    btnEdit
                                ],
                                expand=True
                            ),
                            data=f"{dat['date']}_{c}",
                            on_horizontal_drag_update=self.geser_jari,
                            on_horizontal_drag_end=self.lepas_jari
                        )
                    )
                )
                self.listItemsColumn.controls.append(
                    ft.Divider(height=1, color="#000000"),
                )
                c += 1
            self.itemsColumn.controls = [self.dateContainer, self.listItemsColumn, ft.Container(height=30)]
            self.itemsContainer.content = self.itemsColumn

            self.ui.shoppingList.controls.insert(0, self.itemsContainer)

        _balance = balance["data"]["balance"]
        _income = 0
        _outcome = 0
        for dat in balance["data"]["data"]:
            if dat["income"]:
                _income = dat["income"][-1]
            if dat["outcome"]:
                _outcome = dat["outcome"][-1]
        self.ui.incomeBtn.content = f"Rp.{_income:,},00"
        self.ui.outcomeBtn.content = f"Rp.{_outcome:,},00"
        self.ui.currentBalance.value = f"Rp.{_balance:,},00"

    def confirm_item(self, e):
        with open(f"{self.baseDir}/data/catatan.json", "rb") as f:
            data = json.loads(f.read())
        with open(f"{self.baseDir}/data/balance.json", "rb") as f2:
            balance = json.loads(f2.read())

        itemName = self.ui.itemDisplay.content.controls[0].value
        count = int(self.ui.itemDisplay.content.controls[1].value)
        price = count * int(self.ui.itemDisplay.content.controls[2].value)

        if self.attrs.itemStatus.lower() == "add":
            if balance["data"]["balance"] < price:
                self.ui.insufficientBalance.open = True
                self.ui.page.show_dialog(self.ui.insufficientBalance)
            else:
                for i, dat in enumerate(data["data"]):
                    if dat["date"] == f"{datetime.now().strftime("%d/%m/%Y")}":
                        dat["items"].append({
                            "itemName":itemName,
                            "count":count,
                            "price":price
                        })
                        break
                else:
                    data["data"].append({
                        "date":datetime.now().strftime("%d/%m/%Y"),
                        "items":[{
                            "itemName":itemName,
                            "count":count,
                            "price":price
                        }]
                    })

                for dat in balance["data"]["data"]:
                    if dat["date"] == f"{datetime.now().strftime("%d/%m/%Y")}":
                        dat["outcome"].append(price)
                        break
                else:
                    balance["data"]["data"].append({
                        "date":datetime.now().strftime("%d/%m/%Y"),
                        "income":[],
                        "outcome":[price]
                    })
                balance["data"]["balance"] -= price
        elif self.attrs.itemStatus.lower() == "edit":
            if balance["data"]["balance"] + (self.attrs.lastPrice - price) < 0:
                self.ui.insufficientBalance.open = True
                self.ui.page.show_dialog(self.ui.insufficientBalance)
            else:
                for i, dat in enumerate(data["data"]):
                    if self.attrs.itemEditDate == dat["date"]:
                        dat["items"][self.attrs.itemEditIndex]["itemName"] = itemName
                        dat["items"][self.attrs.itemEditIndex]["count"] = count
                        dat["items"][self.attrs.itemEditIndex]["price"] = price
                        balance["data"]["data"][i]["outcome"][self.attrs.itemEditIndex] = price
                balance["data"]["balance"] += (self.attrs.lastPrice - price)

        
        with open(f"{self.baseDir}/data/catatan.json", "wb") as f:
            f.write(json.dumps(data).encode())
            f.close()

        with open(f"{self.baseDir}/data/balance.json", "wb") as f2:
            f2.write(json.dumps(balance).encode())
            f2.close()
        
        self.ui.itemDisplay.content.controls[0].value = ""
        self.ui.itemDisplay.content.controls[1].value = "1"
        self.ui.itemDisplay.content.controls[2].value = ""
        self.ui.itemDisplay.actions.controls[1].bgcolor="#707070"
        self.ui.itemDisplay.actions.controls[1].disabled=True
        self.ui.itemDisplay.open = False
        self.attrs.btnClick = False
        self.show_list_items()
        self.ui.page.update()

    def confirm_income(self, e):
        with open(f"{self.baseDir}/data/balance.json", "rb") as f:
            balance = json.loads(f.read())
        try:
            income = int(self.ui.incomeDisplay.content.value)
            balance["data"]["balance"] += income

            for dat in balance["data"]["data"]:
                if dat["date"] == f"{datetime.now().strftime("%d/%m/%Y")}":
                    dat["income"].append(income)
                    break
            else:
                balance["data"]["data"].append({
                    "date":f"{datetime.now().strftime("%d/%m/%Y")}",
                    "income":[income],
                    "outcome":[]
                })

            self.ui.incomeDisplay.content.value = ""
            self.ui.incomeDisplay.actions.bgcolor="#707070"
            self.ui.incomeDisplay.actions.disabled=True
            self.ui.incomeDisplay.open = False
            self.attrs.btnClick = False
            with open(f"{self.baseDir}/data/balance.json", "wb") as f:
                f.write(json.dumps(balance).encode())
                f.close()

            self.show_list_items()
            self.ui.page.update()
        except Exception as e:
            print(e)

    def open_income_display(self, e):
        self.ui.incomeDisplay.open = True
        self.ui.addBtn.rotate = 0
        self.ui.addItems.bottom = 12
        self.ui.addIncome.bottom = 12
        self.ui.page.show_dialog(self.ui.incomeDisplay)
        self.ui.page.update()

    def close_income_display(self, e):
        self.ui.incomeDisplay.content.value = ""
        self.ui.incomeDisplay.actions.bgcolor="#707070"
        self.ui.incomeDisplay.actions.disabled=True
        self.ui.incomeDisplay.open = False
        self.attrs.btnClick = False
        self.ui.addBtn.rotate = 0
        self.ui.addItems.bottom = 12
        self.ui.addIncome.bottom = 12
        self.ui.page.update()

    def close_delete_display(self, e):
        self.ui.deleteItem.open = False
        self.attrs.btnClick = False
        self.ui.addBtn.rotate = 0
        self.ui.addItems.bottom = 12
        self.ui.addIncome.bottom = 12
        self.ui.page.update()

    def enable_confirm_income_btn(self, e):
        nominal = self.ui.incomeDisplay.content.value
        if nominal != "":
            self.ui.incomeDisplay.actions.disabled = False
            self.ui.incomeDisplay.actions.bgcolor = "#089b0f"
        else:
            self.ui.incomeDisplay.actions.disabled = True
            self.ui.incomeDisplay.actions.bgcolor = "#707070"
        self.ui.incomeDisplay.actions.update()

    def edit_display(self, e):
        for (k, v), (k2, v2), (k3, v3) in zip(self.nodes.items(), self.btnEdits.items(), self.btnDeletes.items()):
            v.offset = ft.Offset(0, 0)
            v2.opacity = 0
            v2.disabled = True
            v3.opacity = 0
            v3.disabled = True

        with open(f"{self.baseDir}/data/catatan.json", "rb") as f:
            data = json.loads(f.read())

        self.attrs.itemStatus = "edit"
        self.attrs.itemEditDate = e.control.parent.parent.data.split("_")[0]
        self.attrs.itemEditIndex = e.control.data

        for dat in (data["data"]):
            if self.attrs.itemEditDate == dat["date"]:
                self.ui.itemDisplay.content.controls[0].value = dat["items"][self.attrs.itemEditIndex]["itemName"]
                self.ui.itemDisplay.content.controls[1].value = dat["items"][self.attrs.itemEditIndex]["count"]
                self.ui.itemDisplay.content.controls[2].value = dat["items"][self.attrs.itemEditIndex]["price"] // dat["items"][self.attrs.itemEditIndex]["count"]
                self.attrs.lastPrice = dat["items"][self.attrs.itemEditIndex]["price"]
                break
        self.ui.itemDisplay.open = True
        self.ui.itemDisplay.title.controls[0].value = "Edit Item"
        self.ui.page.show_dialog(self.ui.itemDisplay)
        self.ui.page.update()

    def delete_item_display(self, e):
        for (k, v), (k2, v2), (k3, v3) in zip(self.nodes.items(), self.btnEdits.items(), self.btnDeletes.items()):
            v.offset = ft.Offset(0, 0)
            v2.opacity = 0
            v2.disabled = True
            v3.opacity = 0
            v3.disabled = True
            
        self.attrs.itemDeleteDate = e.control.parent.parent.data.split("_")[0]
        self.attrs.itemDeleteIndex = e.control.data
        self.ui.deleteItem.open = True
        self.ui.page.show_dialog(self.ui.deleteItem)
        self.ui.page.update()

    def delete_item(self, e):
        with open(f"{self.baseDir}/data/catatan.json", "rb") as f:
            data = json.loads(f.read())
        with open(f"{self.baseDir}/data/balance.json", "rb") as f:
            balance = json.loads(f.read())

        date = self.attrs.itemDeleteDate
        index = self.attrs.itemDeleteIndex

        for i, dat in enumerate(data["data"]):
            if date != dat["date"]:
                continue

            if e.control.data == 1:
                balance["data"]["balance"] += dat["items"][index]["price"]
            del balance["data"]["data"][i]["outcome"][index]

            del dat["items"][index]
            if not dat["items"]:
                del data["data"][i]

        with open(f"{self.baseDir}/data/catatan.json", "wb") as f:
            f.write(json.dumps(data).encode())
            f.close()
        with open(f"{self.baseDir}/data/balance.json", "wb") as f2:
            f2.write(json.dumps(balance).encode())
            f2.close()

        self.ui.deleteItem.open = False
        self.show_list_items()
        self.ui.page.update()

    def geser_jari(self, e: ft.DragUpdateEvent):
        c = e.control.data
        for (k, v), (k2, v2), (k3, v3) in zip(self.nodes.items(), self.btnEdits.items(), self.btnDeletes.items()):
            if k != c and k2 != c and k3 != c:
                v.offset = ft.Offset(0, 0)
                v2.opacity = 0
                v2.disabled = True
                v3.opacity = 0
                v3.disabled = True
                continue
            offset_x = (self.nodes[c].offset.x or 0) + e.local_delta.x * 0.005
            self.nodes[c].offset = ft.Offset(offset_x, 0)
            self.btnEdits[c].opacity = 1
            self.btnEdits[c].disabled = False
            self.btnDeletes[c].opacity = 1
            self.btnDeletes[c].disabled = False
        self.ui.page.update()

    def lepas_jari(self, e: ft.DragEndEvent):
        c = e.control.data
        if (self.nodes[c].offset.x or 0) < -0.2:
            self.nodes[c].offset = ft.Offset(-0.2, 0)
            self.btnEdits[c].opacity = 1
            self.btnEdits[c].disabled = False
            self.btnDeletes[c].opacity = 1
            self.btnDeletes[c].disabled = False
        else:
            self.nodes[c].offset = ft.Offset(0, 0)
            self.btnEdits[c].opacity = 0
            self.btnEdits[c].disabled = True
            self.btnDeletes[c].opacity = 0
            self.btnDeletes[c].disabled = True
        self.nodes[c].update()
        self.btnEdits[c].update()
        self.btnDeletes[c].update()


    def atur_tinggi_panel(self, lebar: float, tinggi: float):
        if lebar <= 588:
            self.ui.balanceColumn.height = 220
            self.ui.bodyStack.height = tinggi - 320
        else:
            self.ui.balanceColumn.height = tinggi if tinggi < 400 else 260
            self.ui.bodyStack.height = tinggi
    
    def saat_ukuran_berubah(self, e: ft.PageResizeEvent):
        self.atur_tinggi_panel(e.width, e.height)
        self.ui.page.update()

    def on_chart_event(self, e: fch.PieChartEvent):
        for idx, section in enumerate(e.control.sections):
            if idx == e.section_index:
                section.radius = 46
                section.title_style = ft.TextStyle(
                    size=15, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD
                )
            else:
                section.radius = 40
                section.title_style = ft.TextStyle(
                    size=12, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD
                )

    def on_select_statistic(self, e):
        self.statistic()

    def statistic(self):
        with open(f"{self.baseDir}/data/balance.json", "rb") as f:
            balance = json.loads(f.read())

        month_name = {
            0: "",
            1: "Jan",
            2: "Feb",
            3: "Mar",
            4: "Apr",
            5: "May",
            6: "Jun",
            7: "Jul",
            8: "Aug",
            9: "Sep",
            10: "Okt",
            11: "Nov",
            12: "Des",
        }
        now = datetime.now()
        bulan = now.month
        jumlahHari = min(len(balance["data"]["data"])-1, 11)
        hari = [datetime.strptime(balance["data"]["data"][-1]["date"], "%d/%m/%Y") - timedelta(days=i) for i in range(jumlahHari, -1, -1)]

        dataKeuangan = {}
        for dat in balance["data"]["data"]:
            dataKeuangan[dat["date"]] = [sum(dat["income"]), sum(dat["outcome"])]

        dataTransaksiBulan = defaultdict(lambda:[0, 0])
        totalTransaksiTahun = [0, 0]
        for tanggal, data in dataKeuangan.items():
            date = datetime.strptime(tanggal, "%d/%m/%Y")
            month = int(date.strftime("%m"))
            dataTransaksiBulan[month][0] += data[0]
            dataTransaksiBulan[month][1] += data[1]
            totalTransaksiTahun[0] += data[0]
            totalTransaksiTahun[1] += data[1]

        if self.ui_statistik.filterContain.content.value.lower() == "bulan":
            totalPemasukan = dataTransaksiBulan[bulan][0]
            totalPengeluaran = dataTransaksiBulan[bulan][1]
            totalKeseluruhan = totalPemasukan + totalPengeluaran
            persentaseIncome = totalPemasukan / totalKeseluruhan * 100 if totalKeseluruhan > 0 else 0
            persentaseOutcome = totalPengeluaran / totalKeseluruhan * 100 if totalKeseluruhan > 0 else 0

            # Total Pemasukan
            self.ui_statistik.totalPemasukan.content.controls[1].value = f"Rp. {totalPemasukan:,},00"
            self.ui_statistik.totalPengeluaran.content.controls[1].value = f"Rp. {totalPengeluaran:,},00"

            # PieChart
            self.ui_statistik.pieChart.sections[1].value = persentaseIncome if persentaseIncome > 0 else 0.0001
            self.ui_statistik.pieChart.sections[1].title = f"{persentaseIncome:.2f}%" if persentaseIncome else ""
            self.ui_statistik.pieChart.sections[0].value = persentaseOutcome if persentaseOutcome > 0 else 0.0001
            self.ui_statistik.pieChart.sections[0].title = f"{persentaseOutcome:.2f}%" if persentaseOutcome > 0 else ""

            # Detail PieChart
            self.ui_statistik.pieChartDetail.content.controls[0].value = "Pemasukan (Per Bulan)"
            self.ui_statistik.pieChartDetail.content.controls[1].value = f"{persentaseIncome:.2f}%"
            self.ui_statistik.pieChartDetail.content.controls[2].value = "Pengeluaran (Per Bulan)"
            self.ui_statistik.pieChartDetail.content.controls[3].value = f"{persentaseOutcome:.2f}%"

            # LineChart
            self.ui_statistik.lineChartContain.content.controls[0].controls[0].value = "Total Pemasukan & Pengeluaran (Per Bulan)"
            self.ui_statistik.lineChartContain.content.controls[1].bottom_axis = fch.ChartAxis(
                labels=[
                    fch.ChartAxisLabel(
                        value=i-1,
                        label=ft.Container(
                            content=ft.Text(
                                value=f"{month_name[i]}",
                                size=10,
                                color=ft.Colors.with_opacity(0.5, ft.Colors.ON_SURFACE),
                            ),
                        ),
                    ) for i in range(2, bulan+1, 2)
                ]
            )
            self.ui_statistik.lineChartContain.content.controls[1].min_y = 0
            self.ui_statistik.lineChartContain.content.controls[1].max_y = 100
            self.ui_statistik.lineChartContain.content.controls[1].data_series[0].points = [fch.LineChartDataPoint(i, 0) for i in range(bulan)]
            self.ui_statistik.lineChartContain.content.controls[1].data_series[1].points = [fch.LineChartDataPoint(i, 0) for i in range(bulan)]

            for month, data in dataTransaksiBulan.items():
                if sum(data) > 0:
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[0].points[int(month)-1].x = int(month)-1
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[0].points[int(month)-1].y = data[0] / totalTransaksiTahun[0] * 100
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[0].points[int(month)-1].tooltip = f"Rp. {data[0] / totalTransaksiTahun[0] * 100:.1f}%"

                    self.ui_statistik.lineChartContain.content.controls[1].data_series[1].points[int(month)-1].x = int(month)-1
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[1].points[int(month)-1].y = data[1] / totalTransaksiTahun[1] * 100
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[1].points[int(month)-1].tooltip = f"Rp. {data[1] / totalTransaksiTahun[1] * 100:.1f}%"
        else:
            date = now.strftime("%d/%m/%Y")
            income = 0
            outcome = 0
            persentaseIncome = 0
            persentaseOutcome = 0
            if date in dataKeuangan:
                income = dataKeuangan[date][0] if dataKeuangan[date] else 0
                outcome = dataKeuangan[date][1] if dataKeuangan[date] else 0
                persentaseIncome = dataKeuangan[date][0] / (sum(dataKeuangan[date])) * 100 if dataKeuangan[date][0] else 0
                persentaseOutcome = dataKeuangan[date][1] / (sum(dataKeuangan[date])) * 100 if dataKeuangan[date][1] else 0

            # Total Pemasukan
            self.ui_statistik.totalPemasukan.content.controls[1].value = f"Rp. {income:,},00"
            self.ui_statistik.totalPengeluaran.content.controls[1].value = f"Rp. {outcome:,},00"

            # PieChart
            self.ui_statistik.pieChart.sections[1].value = persentaseIncome if persentaseIncome > 0 else 0.0001
            self.ui_statistik.pieChart.sections[1].title = f"{persentaseIncome:.2f}%" if persentaseIncome > 0 else ""
            self.ui_statistik.pieChart.sections[0].value = persentaseOutcome if persentaseOutcome > 0 else 0.0001
            self.ui_statistik.pieChart.sections[0].title = f"{persentaseOutcome:.2f}%" if persentaseOutcome > 0 else ""

            # Detail PieChart
            self.ui_statistik.pieChartDetail.content.controls[0].value = "Pemasukan (Per Hari)"
            self.ui_statistik.pieChartDetail.content.controls[1].value = f"{persentaseIncome:.2f}%"
            self.ui_statistik.pieChartDetail.content.controls[2].value = "Pengeluaran (Per Hari)"
            self.ui_statistik.pieChartDetail.content.controls[3].value = f"{persentaseOutcome:.2f}%"

            # LineChart
            self.ui_statistik.lineChartContain.content.controls[0].controls[0].value = "Total Pemasukan & Pengeluaran (Per Hari)"
            self.ui_statistik.lineChartContain.content.controls[1].bottom_axis = fch.ChartAxis(
                labels=[
                    fch.ChartAxisLabel(
                        value=i,
                        label=ft.Container(
                            content=ft.Text(
                                value=f"{hari[i].strftime('%a')}",
                                size=10,
                                color=ft.Colors.with_opacity(0.5, ft.Colors.ON_SURFACE),
                            ),
                        ),
                    ) for i in range(0, len(hari), 2)
                ]
            )
            self.ui_statistik.lineChartContain.content.controls[1].min_y = 0
            self.ui_statistik.lineChartContain.content.controls[1].max_y = 100
            self.ui_statistik.lineChartContain.content.controls[1].data_series[0].points = [fch.LineChartDataPoint(i, 0) for i in range(len(hari))]
            self.ui_statistik.lineChartContain.content.controls[1].data_series[1].points = [fch.LineChartDataPoint(i, 0) for i in range(len(hari))]

            dataIncomeMingguan = [dataKeuangan[h.strftime("%d/%m/%Y")][0] for h in hari if h.strftime("%d/%m/%Y") in dataKeuangan]
            dataOutcomeMingguan = [dataKeuangan[h.strftime("%d/%m/%Y")][1] for h in hari if h.strftime("%d/%m/%Y") in dataKeuangan]
            for i, h in enumerate(hari):
                date = h.strftime("%d/%m/%Y")
                if date in dataKeuangan:
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[0].points[i].x = i
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[0].points[i].y = dataKeuangan[date][0] / sum(dataIncomeMingguan) * 100 if dataKeuangan[date][0] else 0
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[0].points[i].tooltip = f"{dataKeuangan[date][0] / sum(dataIncomeMingguan) * 100 if dataKeuangan[date][0] else 0:.1f}%"

                    self.ui_statistik.lineChartContain.content.controls[1].data_series[1].points[i].x = i
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[1].points[i].y = dataKeuangan[date][1] / sum(dataOutcomeMingguan) * 100 if dataKeuangan[date][1] else 0
                    self.ui_statistik.lineChartContain.content.controls[1].data_series[1].points[i].tooltip = f"{dataKeuangan[date][1] / sum(dataOutcomeMingguan) * 100 if dataKeuangan[date][1] else 0:.1f}%"
            
        self.ui_statistik.page.update()

    # Routing
    async def open_income_list(self, e):
        await self.ui.page.push_route("/incomes")

        self.ui_income.listIncome.controls.clear()

        with open(f"{self.baseDir}/data/balance.json", "rb") as f:
            data = json.loads(f.read())

        for dat in data["data"]["data"]:
            for income in dat["income"]:
                self.ui_income.listIncome.controls.append(
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Text(f"{dat['date']}", color="#000000"),
                                ft.Text(f"+Rp.{income:,},00", color="#009c0d", weight="bold")
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            margin=13
                        )
                    )
                )
                self.ui_income.listIncome.controls.append(
                    ft.Divider(height=1, color="#000000")
                )
        self.ui_income.page.update()

    async def open_outcome_list(self, e):
        await self.ui.page.push_route("/outcomes")

        self.ui_outcome.listOutcome.controls.clear()
        
        with open(f"{self.baseDir}/data/balance.json", "rb") as f:
            data = json.loads(f.read())

        for dat in data["data"]["data"]:
            for outcome in dat["outcome"]:
                self.ui_outcome.listOutcome.controls.append(
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Text(f"{dat['date']}", color="#000000"),
                                ft.Text(f"-Rp.{outcome:,},00", color="#ff0000", weight="bold")
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            margin=13
                        )
                    )
                )
                self.ui_outcome.listOutcome.controls.append(
                    ft.Divider(height=1, color="#000000")
                )
        self.ui_outcome.page.update()

    async def open_statistik(self, e):
        await self.ui.page.push_route("/statistik")
        self.statistic()

        self.ui_statistik.page.update()