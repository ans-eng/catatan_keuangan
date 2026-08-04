import flet as ft
from ui_app import Home, Incomes, Outcomes, Statistik
from functions import Functions


def main(page: ft.Page):
    page.window.width = 360
    page.window.height = 690

    ui_home = Home(page)
    ui_income = Incomes(page)
    ui_outcome = Outcomes(page)
    ui_statistik = Statistik(page)
    functions = Functions(ui_home, ui_income, ui_outcome, ui_statistik)

    functions.make_files()

    page.on_resize = functions.saat_ukuran_berubah
    ui_home.addBtn.on_click = functions.btn_add
    ui_home.addItems.on_click = functions.add_items
    ui_home.itemDisplay.title.controls[1].on_click = functions.close_display
    ui_home.itemDisplay.content.controls[0].on_change = functions.enable_confirm_btn
    ui_home.itemDisplay.content.controls[1].on_change = functions.enable_confirm_btn
    ui_home.itemDisplay.content.controls[2].on_change = functions.enable_confirm_btn
    ui_home.itemDisplay.actions.controls[0].on_click = functions.close_display
    ui_home.itemDisplay.actions.controls[1].on_click = functions.confirm_item

    ui_home.incomeDisplay.title.controls[1].on_click = functions.close_income_display
    ui_home.incomeDisplay.content.on_change = functions.enable_confirm_income_btn
    ui_home.incomeDisplay.actions.on_click = functions.confirm_income
    ui_home.addIncome.on_click = functions.open_income_display

    ui_home.deleteItem.title.controls[1].on_click = functions.close_delete_display
    ui_home.deleteItem.content.controls[0].on_click = functions.delete_item
    ui_home.deleteItem.content.controls[1].on_click = functions.delete_item

    ui_home.menuBar.controls[0].controls[0].on_click = functions.open_income_list
    ui_home.menuBar.controls[0].controls[1].on_click = functions.open_outcome_list
    ui_home.menuBar.controls[0].controls[2].on_click = functions.open_statistik
    
    ui_home.incomeBtn.on_click = functions.open_income_list
    ui_home.outcomeBtn.on_click = functions.open_outcome_list

    ui_statistik.filterContain.content.on_select = functions.on_select_statistic
    ui_statistik.pieChart.on_event = functions.on_chart_event

    functions.show_list_items()

    def route_change():
        page.views.clear()
        page.views.append(
            ft.View(
                route="/",
                padding=0,
                controls=[
                    ft.GestureDetector(
                        content=ui_home.widgets,
                        on_tap=functions.reset_ui,
                        expand=True
                    ),
                ],
            )
        )
        if page.route == "/incomes":
            page.views.append(
                ft.View(
                    route="/incomes",
                    padding=0,
                    controls=[
                        ui_income.widgets
                    ],
                )
            )
        if page.route == "/outcomes":
            page.views.append(
                ft.View(
                    route="/outcomes",
                    padding=0,
                    controls=[
                        ui_outcome.widgets
                    ],
                )
            )
        if page.route == "/statistik":
            page.views.append(
                ft.View(
                    route="/statistik",
                    padding=0,
                    controls=[
                        ui_statistik.widgets
                    ]
                )
            )
        page.update()

    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            top_view = page.views[-1]
            await page.push_route(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()


if __name__ == "__main__":
    ft.run(main)