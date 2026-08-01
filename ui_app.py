import flet as ft


class Home:
    def __init__(self, page: ft.Page):
        self.page = page
        self.widgets = ft.Column()

        self.header = ft.Container()
        self.headerRow = ft.Row()
        self.title = ft.Text()
        self.menuBar = ft.MenuBar()

        self.body = ft.Container()
        self.bodyColumn = ft.Column()
        self.balanceColumn = ft.Column()
        self.balanceCard = ft.Container()
        self.balanceCardColumn = ft.Column()
        self.balanceText = ft.Text()
        self.currentBalance = ft.Text()
        self.incomeOutcomeRow = ft.Row()
        self.incomeBtn = ft.Button()
        self.outcomeBtn = ft.Button()

        self.bodyStack = ft.Stack()
        self.shoppingList = ft.Column()
        self.btnStack = ft.Stack()
        self.addBtn = ft.IconButton()
        self.addItems = ft.IconButton()
        self.addIncome = ft.IconButton()

        self.itemDisplay = ft.AlertDialog()
        self.incomeDisplay = ft.AlertDialog()
        self.insufficientBalance = ft.AlertDialog()
        self.deleteItem = ft.AlertDialog()

        self.header.bgcolor = "#252525"
        self.header.padding = 12
        self.title.value = "Catatan\nBelanjaan"
        self.title.size = 20
        self.title.weight = "bold"

        self.menuBar.style = ft.MenuStyle(
            padding=0,
            bgcolor=ft.Colors.TRANSPARENT,
            shadow_color=ft.Colors.TRANSPARENT,
        )
        self.menuBar.controls = [
            ft.SubmenuButton(
                content=ft.Icon(ft.Icons.MENU, size=30),
                style=ft.ButtonStyle(
                    mouse_cursor={
                        ft.ControlState.HOVERED:ft.MouseCursor.CLICK,
                    },
                ),
                controls=[
                    ft.MenuItemButton(
                        content=ft.Text("Income"),
                        leading=ft.Icon(ft.Icons.ARROW_DOWNWARD, color="#009c0d"),
                        width=150,
                        margin=5,
                        style=ft.ButtonStyle(
                            bgcolor={
                                ft.ControlState.HOVERED: (ft.Colors.GREY_800),
                            },
                            mouse_cursor={
                                ft.ControlState.HOVERED:ft.MouseCursor.CLICK,
                            }
                        ),
                    ),
                    ft.MenuItemButton(
                        content=ft.Text("Income"),
                        leading=ft.Icon(ft.Icons.ARROW_UPWARD, color=ft.Colors.RED),
                        width=150,
                        margin=5,
                        style=ft.ButtonStyle(
                            bgcolor={
                                ft.ControlState.HOVERED: (ft.Colors.GREY_800),
                            },
                            mouse_cursor={
                                ft.ControlState.HOVERED:ft.MouseCursor.CLICK,
                            }
                        ),
                    ),
                ]
            )
        ]

        self.body.bgcolor = "#ffffff"
        self.body.expand = True
        self.balanceCard.border = ft.Border.all(color="#000000", width=2)
        self.balanceCard.border_radius = ft.border_radius.BorderRadius.all(8)
        self.balanceCard.expand = True
        self.balanceCard.margin = 12
        self.balanceCard.padding = 12

        self.headerRow.alignment = ft.MainAxisAlignment.SPACE_BETWEEN
        self.headerRow.controls = [self.title, self.menuBar]
        self.header.content = self.headerRow

        self.balanceText.value = "Saldo:"
        self.balanceText.color = "#000000"
        self.balanceText.weight = "bold"
        self.balanceText.size = 23
        self.currentBalance.value = "Rp. 0,00"
        self.currentBalance.overflow = ft.TextOverflow.ELLIPSIS
        self.currentBalance.color = "#000000"
        self.currentBalance.weight = ft.FontWeight.W_900
        self.currentBalance.size = 35
        self.balanceCardColumn.horizontal_alignment = "STRETCH"
        self.balanceCardColumn.alignment = ft.MainAxisAlignment.SPACE_BETWEEN

        self.incomeBtn.icon = ft.Icons.ADD
        self.incomeBtn.col = {"xs":6, "sm":12, "lg":12}
        self.incomeBtn.expand = True
        self.incomeBtn.content = "Rp. 0,00"
        self.incomeBtn.color = "#ffffff"
        self.incomeBtn.bgcolor = "#089b0f"
        self.incomeBtn.style = ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK, text_style=ft.TextStyle(overflow=ft.TextOverflow.ELLIPSIS, size=13), icon_size=10)
        self.outcomeBtn.icon = ft.Icons.REMOVE
        self.outcomeBtn.col = {"xs":6, "sm":12, "lg":12}
        self.outcomeBtn.expand = True
        self.outcomeBtn.content = "Rp. 0,00"
        self.outcomeBtn.color = "#ffffff"
        self.outcomeBtn.bgcolor = "#ff0000"
        self.outcomeBtn.style = ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK, text_style=ft.TextStyle(overflow=ft.TextOverflow.ELLIPSIS, size=13), icon_size=10)
        self.incomeOutcomeRow.controls = [
            ft.ResponsiveRow(
                expand=True,
                controls=[
                    self.incomeBtn,
                    self.outcomeBtn
                ]
            )
        ]
        self.balanceCardColumn.controls = [self.balanceText, self.currentBalance, self.incomeOutcomeRow]
        self.balanceCard.content = self.balanceCardColumn

        self.itemDisplay.modal = True
        self.itemDisplay.title = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("Add Items", weight="bold", size=20),
                ft.IconButton(icon=ft.Icons.CLOSE)
            ]
        )
        self.itemDisplay.content = ft.Column(
            height=190,
            controls=[
                ft.TextField(label="Item Name"),
                ft.TextField(label="Count", value="1"),
                ft.TextField(label="Price"),
            ]
        )
        self.itemDisplay.actions = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Button(content="Cencel", color="#ffffff", bgcolor="#ff0000"),
                ft.Button(content="Confirm", color="#ffffff", bgcolor="#707070", disabled=True),
            ]
        )

        self.incomeDisplay.modal = True
        self.incomeDisplay.title = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("Add Income", weight="bold", size=20),
                ft.IconButton(icon=ft.Icons.CLOSE)
            ]
        )
        self.incomeDisplay.content = ft.TextField(label="Nominal")
        self.incomeDisplay.actions = ft.Button(content="Confirm", color="#ffffff", bgcolor="#707070", disabled=True)

        self.insufficientBalance.title = ft.Text(
            "Warning!",
            color=ft.Colors.RED,
            weight=ft.FontWeight.W_800,
            size=25
        )
        self.insufficientBalance.content = ft.Text(
            "Saldo anda kurang ",
            weight="bold",
            size=17,
            color=ft.Colors.WHITE
        )

        self.deleteItem.modal = True
        self.deleteItem.title = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("Delete Item", weight="bold", size=20),
                ft.IconButton(icon=ft.Icons.CLOSE)
            ]
        )
        self.deleteItem.content = ft.Column(
            height=100,
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Button(
                    content="Kembalikan Saldo",
                    expand=True,
                    data=1,
                    bgcolor=ft.Colors.BLUE_800,
                    color=ft.Colors.WHITE
                ),
                ft.Button(
                    content="Hapus Saja",
                    expand=True,
                    data=0,
                    bgcolor=ft.Colors.RED,
                    color=ft.Colors.WHITE
                ),
            ]
        )

        self.addBtn.icon = ft.Icons.ADD
        self.addBtn.icon_size = 40
        self.addBtn.bgcolor = "#103d52"
        self.addBtn.right = 12
        self.addBtn.bottom = 12
        self.addBtn.animate_rotation = ft.Animation(300, ft.AnimationCurve.EASE_IN_OUT)
        self.addBtn.style = ft.ButtonStyle(mouse_cursor=ft.MouseCursor.CLICK)
        self.addItems.icon = ft.Icons.BOOK
        self.addItems.icon_size = 29
        self.addItems.bgcolor = "#084883"
        self.addItems.right = 18
        self.addItems.bottom = 12
        self.addItems.animate_position = ft.Animation(300, ft.AnimationCurve.EASE_IN_OUT)
        self.addItems.style = ft.ButtonStyle(mouse_cursor=ft.MouseCursor.CLICK)
        self.addIncome.icon = ft.Icons.ARROW_DOWNWARD
        self.addIncome.icon_size = 29
        self.addIncome.bgcolor = "#009c0d"
        self.addIncome.right = 18
        self.addIncome.bottom = 12
        self.addIncome.animate_position = ft.Animation(300, ft.AnimationCurve.EASE_IN_OUT)
        self.addIncome.style = ft.ButtonStyle(mouse_cursor=ft.MouseCursor.CLICK)
        self.btnStack.controls = [self.addItems, self.addIncome, self.addBtn]

        self.bodyStack.expand = True
        self.bodyStack.col = {"xs":12, "sm":6, "lg":6}
        self.bodyStack.animate_size = ft.Animation(500, ft.AnimationCurve.ELASTIC_OUT)
        self.bodyStack.height = self.page.height - 320
        self.bodyStack.controls = [self.shoppingList, self.btnStack]

        self.balanceColumn.col = {"xs":12, "sm":6, "lg":6}
        self.balanceColumn.animate_size = ft.Animation(500, ft.AnimationCurve.ELASTIC_OUT)
        self.balanceColumn.height=220
        self.balanceColumn.controls = [self.balanceCard]
        self.balanceColumn.height = 230
        self.shoppingList.expand = True
        self.shoppingList.scroll = ft.ScrollMode.AUTO
        self.bodyColumn.controls = [
            ft.ResponsiveRow(
                expand=True,
                controls=[
                    self.balanceColumn,
                    self.bodyStack
                ]
            )
        ]
        self.body.content = self.bodyColumn

        self.widgets.expand = True
        self.widgets.spacing = 0
        self.widgets.controls = [self.header, self.body]

class Incomes:
    def __init__(self, page: ft.Page):
        self.page = page

        self.widgets = ft.Column()
        self.headerBar = ft.AppBar()
        self.bodyContain = ft.Container()
        self.listIncome = ft.Column()

        self.headerBar.title = ft.Text("Incomes", size=20, weight="bold")
        self.headerBar.bgcolor = "#252525"
        self.bodyContain.expand = True
        self.bodyContain.bgcolor = "#ffffff"
        self.listIncome.scroll = ft.ScrollMode.AUTO
        self.bodyContain.content = self.listIncome

        self.widgets.expand = True
        self.widgets.spacing = 0
        self.widgets.controls = [self.headerBar, self.bodyContain]

class Outcomes:
    def __init__(self, page: ft.Page):
        self.page = page

        self.widgets = ft.Column()
        self.headerBar = ft.AppBar()
        self.bodyContain = ft.Container()
        self.listOutcome = ft.Column()

        self.headerBar.title = ft.Text("Outcomes", size=20, weight="bold")
        self.headerBar.bgcolor = "#252525"
        self.bodyContain.expand = True
        self.bodyContain.bgcolor = "#ffffff"
        self.listOutcome.scroll = ft.ScrollMode.AUTO
        self.bodyContain.content = self.listOutcome

        self.widgets.expand = True
        self.widgets.spacing = 0
        self.widgets.controls = [self.headerBar, self.bodyContain]