"""
    example of application with a window: a small control panel of a house
    (all the values are invented: nothing is really switched on)
"""

"""core imports"""
from classes.applications.graphicApplication import GraphicApplication
from classes.tools.timeTools.timeTool import TimeTool

class HouseApplication(GraphicApplication):
    """
        example of graphic application
    """

    def create_window(self):
        window = GraphicApplication.create_window(self)
        window.update({"windowTitle": "Maison", "windowWidth": 1200, "windowHeight": 760, "containerColumns": 4, "containerSpacing": 4})

        return window

    def create(self, className: str, name: str, **values):
        """
            method used for write shorter lines: it creates an element from the name of its class
        """
        return self.get_element_class(className)(elementName=name, readOnly=False, **values)

    def create_widget(self):
        """
            widget shown on the home page of senna: the light, linked with the window
        """
        widget = self.create("GraphicContainer", "widget", containerColumns=1, elementRows=2)
        self.widgetGauge = self.create("RoundGauge", "widgetGauge", displayText="Salon", gaugeValue=80, elementRows=4)
        self.widgetSlider = self.create("Slider", "widgetSlider", sliderValue=80)
        self.widgetSlider.set_change_method(self.change_light)
        self.widgetSwitch = self.create("SwitchButton", "widgetSwitch", inputText="Allumée", switchIsOn=True)
        self.widgetSwitch.set_change_method(self.switch_light)

        for element in [self.widgetGauge, self.widgetSlider, self.widgetSwitch]:
            widget.add_element(element)

        return widget

    def create_content(self, window):
        window.add_element(self.create_welcome())
        window.add_element(self.create_light())
        window.add_element(self.create_air())
        window.add_element(self.create_computer())
        window.add_element(self.create_alert())
        window.add_element(self.create_search())
        window.add_element(self.create_states())

        self.update_clock()
        self.repeat(self.update_clock, 1)

    def create_welcome(self):
        card = self.create("Card", "welcome", cardTitle="Bonjour", cardLightColor="secondAccent", containerColumns=1)
        card.add_element(self.create("Label", "clock", labelSize="bigText", labelIsBold=True, labelAlignment="center"))
        card.add_element(self.create("Label", "weather", displayText="21 °C, ensoleillé", labelColor="quietText", labelAlignment="center"))

        return card

    def create_light(self):
        card = self.create("Card", "light", cardTitle="Lumière du salon", cardLightColor="accent", containerColumns=1, elementRows=2)
        card.add_element(self.create("RoundGauge", "lightGauge", displayText="Intensité", gaugeValue=80, elementRows=5))

        slider = self.create("Slider", "lightSlider", sliderValue=80)
        slider.set_change_method(self.change_light)
        card.add_element(slider)

        switch = self.create("SwitchButton", "lightSwitch", inputText="Allumée", switchIsOn=True)
        switch.set_change_method(self.switch_light)
        card.add_element(switch)

        return card

    def create_air(self):
        card = self.create("Card", "air", cardTitle="Climatisation", cardLightColor="secondAccent", containerColumns=3, elementColumns=2, elementRows=2)
        card.add_element(self.create("RoundGauge", "airGauge", displayText="Froid", gaugeValue=23, gaugeMinimum=16, gaugeMaximum=30, gaugeUnit="°C", gaugeColor="secondAccent", elementColumns=2, elementRows=3))

        for name, icon, text in [("cold", "\u2744", "Froid"), ("hot", "\u2600", "Chaud"), ("wind", "\u2248", "Air")]:
            button = self.create("IconButton", name, buttonIcon=icon, inputText=text, buttonIsMain=name == "cold")
            button.set_change_method(self.choose_air)
            card.add_element(button)

        return card

    def create_computer(self):
        card = self.create("Card", "computer", cardTitle="Ordinateur", containerColumns=1)
        card.add_element(self.create("BarGauge", "memory", displayText="Mémoire", gaugeValue=34, gaugeHasLevels=True))
        card.add_element(self.create("BarGauge", "disk", displayText="Disque", gaugeValue=93, gaugeHasLevels=True))

        return card

    def create_alert(self):
        return self.create("AlertBanner", "alert", alertLevel="error", bannerTitle="Disque presque plein", displayText="7 % libres sur le serveur", elementColumns=2)

    def create_search(self):
        card = self.create("Card", "search", cardTitle="Réglages", containerColumns=1)
        card.add_element(self.create("TextInput", "city", inputText="Nom de la ville"))

        temperature = self.create("NumberInput", "temperature", inputText="Température (16 à 30)", numberMinimum=16, numberMaximum=30)
        temperature.set_change_method(self.change_temperature)
        card.add_element(temperature)

        return card

    def create_states(self):
        card = self.create("Card", "states", cardTitle="Machines", containerColumns=1)
        card.add_element(self.create("StatusLight", "center", displayText="Centre connecté"))
        card.add_element(self.create("StatusLight", "storage", displayText="Stockage arrêté", lightColor="error"))

        return card

    """methods called by the window"""
    def update_clock(self):
        self.get_element("clock").displayText = TimeTool.get_current_datetime().astimezone().strftime("%H:%M:%S")

    def change_light(self, value):
        # the window and the widget show the same light
        for gauge in [self.get_element("lightGauge"), self.widgetGauge]:
            gauge.gaugeValue = value

        for slider in [self.get_element("lightSlider"), self.widgetSlider]:
            slider.sliderValue = value

        for switch in [self.get_element("lightSwitch"), self.widgetSwitch]:
            switch.switchIsOn = value > 0

    def switch_light(self, isOn):
        value = 0

        if isOn:
            value = 80

        self.change_light(value)

    def choose_air(self, name):
        for buttonName in ["cold", "hot", "wind"]:
            self.get_element(buttonName).buttonIsMain = buttonName == name

        self.get_element("airGauge").displayText = self.get_element(name).inputText

    def change_temperature(self, temperature):
        if temperature is not None:
            self.get_element("airGauge").gaugeValue = temperature
