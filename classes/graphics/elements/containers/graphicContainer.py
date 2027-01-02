"""core imports"""
from classes.graphics.elements.graphicElement import *

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic container"
BASIC_CLASS_DESCRIPTION = "class mother of the graphic elements which contain other ones"

class GraphicContainer(GraphicElement):
    """
        element which contains other elements:

            example of use:
                container = GraphicContainer(containerColumns=2, readOnly=False)
                container.add_element(Button(elementName="open", inputText="Open", readOnly=False))
                container.create_widget(window)

            places of the elements:
                containerColumns=0: each element is at its own elementArea
                containerColumns=3: the elements fill 3 columns, from the left to the right (see elementColumns and elementRows for a bigger element)

            the elements are saved with the container: to_dict describes all its content

            heritage:
                MainClass
                GraphicElement

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                elementName: str
                elementArea: list
                elementColumns: int
                elementRows: int
                elementIsVisible: bool
                elementIsEnabled: bool
                containerColumns: int
                containerSpacing: int
                containerColumnWidth: int
                containerRowHeight: int
                containerMaximumRowHeight: int

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                graphic container informations:
                    containerColumns: number of columns, 0 if the elements choose their own place (int)
                    containerSpacing: space between the elements, in pixels (int)
                    containerColumnWidth: smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int)
                    containerRowHeight: smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int)
                    containerMaximumRowHeight: biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: GraphicContainer)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: GraphicContainer)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: GraphicContainer)

                check methods:
                    check_containerColumns_conformity: method used for check the containerColumns attribute conformity (return: bool)
                    check_containerSpacing_conformity: method used for check the containerSpacing attribute conformity (return: bool)
                    check_containerColumnWidth_conformity: method used for check the containerColumnWidth attribute conformity (return: bool)
                    check_containerRowHeight_conformity: method used for check the containerRowHeight attribute conformity (return: bool)
                    check_containerMaximumRowHeight_conformity: method used for check the containerMaximumRowHeight attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                elements methods:
                    get_elements: method used for get the elements of the container (return: dict ({name: GraphicElement}))
                    get_element: method used for get an element of the container, or of the containers that it contains (return: GraphicElement (None if the name is unknown))
                    contains: method used for know if an element is in the container, or in the containers that it contains (return: bool)
                    add_element: method used for add an element at the end of the container, it is shown immediately if the container is shown (return: bool (False if the class is locked, if the element has no name or if the name is already used))
                    remove_element: method used for remove an element from the container (return: bool (False if the class is locked or if the name is unknown))
                    replace_elements: method used for replace all the elements together: they are placed only one time (return: bool (False if the class is locked or if an element is not conform))
                    change_element: method used for change an attribute of an element only if it is different: a useless change would draw it again (return: bool (True if the element changed))
                    set_return_method: method used for choose the method called when the user presses the key Enter in a field of the container, it receives nothing (return: bool (False if the value is not a method))
                    get_text_inputs: method used for get the fields of the container where the user writes a text (return: list (of TextInput))
                    receive_return: method called when the user presses the key Enter in a field: an other field still empty receives the keyboard, else the method is called (return: None)

                place methods:
                    get_content_area: method used for get the area of the elements, written again by the daughters which have a title or a border (return: tuple)
                    get_columns_count: method used for know how many columns can be used in a width (return: int (from 1 to containerColumns, 0 if the container has no columns))
                    get_cells: method used for calculate the column and the row of each visible element: each one takes the first free place (return: dict ({name: (column, row, columns, rows)}))
                    place_cells: method used by get_cells for place the visible elements one after the other (return: dict ({name: (column, row, columns, rows)}))
                    get_element_rows: method used for know how many rows an element needs: the spaces between its rows are also used by the element (return: int)
                    place_elements: method used for place all the elements, called when the size or the content changes (return: None)
                    get_content_widget: method used for get the widget which contains the elements (return: QtDrawnWidget (None if the container is not shown))
                    get_content_size: method used for get the size where the elements are placed (return: tuple (width, height))
                    set_content_height: method used by place_elements for give the height needed by the elements: only a window can be higher than its screen, see GraphicWindow (return: None)

                widget methods:
                    create_widget: method used for show the container, then all its elements (return: QtDrawnWidget (None if the widget can not be created))
                    remove_widget: method used for remove the container and its elements from the window (return: bool (False if the container has no widget))
                    on_resize: method called when the size changes: the elements are placed again (return: None)
                    redraw_all: method used for place and draw again the container and all its elements (example: after a change of theme) (return: None)

                restore methods:
                    restore_informations: method used for create again the elements of the container, called by __init_from_dict__ (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # a container is behind its elements, and it is drawn again at each of their changes: its picture is kept
    keepsPicture = True

    # value chosen by the daughters: an element which takes all the columns is a title, the next elements stay under it
    keepsSections = False

    # elements of the container ({name: GraphicElement})
    _elements = None

    def __init__(self, containerColumns: int = 0, containerSpacing: int = 12, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "GraphicContainer", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicContainer", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicElement.__init__(self,
                                    elementName=elementName,
                                    elementArea=elementArea,
                                    elementColumns=elementColumns,
                                    elementRows=elementRows,
                                    elementIsVisible=elementIsVisible,
                                    elementIsEnabled=elementIsEnabled,
                                    id=id,
                                    readOnly=readOnly,
                                    classType=classType,
                                    description=description,
                                    extraData=extraData,
                                    classId=classId,
                                    classLevel=classLevel,
                                    classCode=classCode,
                                    className=className,
                                    isActive=isActive,
                                    instanceVersion=instanceVersion,
                                    classDescription=classDescription,
                                    tags=tags,
                                    sourceName=sourceName,
                                    timeToLive=timeToLive,
                                    priority=priority
                                    )

            if containerColumns == 0 or GraphicElement.check_cells_conformity(containerColumns):
                if QtTool.check_number_conformity(containerSpacing) and containerSpacing >= 0:
                    if QtTool.check_number_conformity(containerColumnWidth) and containerColumnWidth >= 0:
                        if QtTool.check_number_conformity(containerRowHeight) and containerRowHeight >= 0:
                            if QtTool.check_number_conformity(containerMaximumRowHeight) and containerMaximumRowHeight >= 0:
                                self._containerColumns = containerColumns
                                self._containerSpacing = containerSpacing
                                self._containerColumnWidth = containerColumnWidth
                                self._containerRowHeight = containerRowHeight
                                self._containerMaximumRowHeight = containerMaximumRowHeight
                            else:
                                raise TypeError("containerMaximumRowHeight must be a positive number or 0")
                        else:
                            raise TypeError("containerRowHeight must be a positive number or 0")
                    else:
                        raise TypeError("containerColumnWidth must be a positive number or 0")
                else:
                    raise TypeError("containerSpacing must be a positive number or 0")
            else:
                raise TypeError("containerColumns must be a positive int or 0")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def containerColumns(self):
        return self._containerColumns

    @containerColumns.setter
    def containerColumns(self, value):
        if self.readOnly == False:
            if value == 0 or GraphicElement.check_cells_conformity(value):
                self._containerColumns = value
                self.update_update_informations()
            else:
                raise TypeError("containerColumns must be a positive int or 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def containerSpacing(self):
        return self._containerSpacing

    @containerSpacing.setter
    def containerSpacing(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value) and value >= 0:
                self._containerSpacing = value
                self.update_update_informations()
            else:
                raise TypeError("containerSpacing must be a positive number or 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def containerColumnWidth(self):
        return self._containerColumnWidth

    @containerColumnWidth.setter
    def containerColumnWidth(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value) and value >= 0:
                self._containerColumnWidth = value
                self.update_update_informations()
            else:
                raise TypeError("containerColumnWidth must be a positive number or 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def containerRowHeight(self):
        return self._containerRowHeight

    @containerRowHeight.setter
    def containerRowHeight(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value) and value >= 0:
                self._containerRowHeight = value
                self.update_update_informations()
            else:
                raise TypeError("containerRowHeight must be a positive number or 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def containerMaximumRowHeight(self):
        return self._containerMaximumRowHeight

    @containerMaximumRowHeight.setter
    def containerMaximumRowHeight(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value) and value >= 0:
                self._containerMaximumRowHeight = value
                self.update_update_informations()
            else:
                raise TypeError("containerMaximumRowHeight must be a positive number or 0")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_containerColumns_conformity(self):
        """
            method used for check the containerColumns attribute conformity

                return:
                    bool
        """
        containerColumnsIsConform = False

        if self.containerColumns == 0 or GraphicElement.check_cells_conformity(self.containerColumns):
            containerColumnsIsConform = True

        return containerColumnsIsConform

    def check_containerSpacing_conformity(self):
        """
            method used for check the containerSpacing attribute conformity

                return:
                    bool
        """
        containerSpacingIsConform = False

        if QtTool.check_number_conformity(self.containerSpacing) and self.containerSpacing >= 0:
            containerSpacingIsConform = True

        return containerSpacingIsConform

    def check_containerColumnWidth_conformity(self):
        """
            method used for check the containerColumnWidth attribute conformity

                return:
                    bool
        """
        containerColumnWidthIsConform = False

        if QtTool.check_number_conformity(self.containerColumnWidth) and self.containerColumnWidth >= 0:
            containerColumnWidthIsConform = True

        return containerColumnWidthIsConform

    def check_containerRowHeight_conformity(self):
        """
            method used for check the containerRowHeight attribute conformity

                return:
                    bool
        """
        containerRowHeightIsConform = False

        if QtTool.check_number_conformity(self.containerRowHeight) and self.containerRowHeight >= 0:
            containerRowHeightIsConform = True

        return containerRowHeightIsConform

    def check_containerMaximumRowHeight_conformity(self):
        """
            method used for check the containerMaximumRowHeight attribute conformity

                return:
                    bool
        """
        containerMaximumRowHeightIsConform = False

        if QtTool.check_number_conformity(self.containerMaximumRowHeight) and self.containerMaximumRowHeight >= 0:
            containerMaximumRowHeightIsConform = True

        return containerMaximumRowHeightIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicElement.check_attributes_conformity(self):
            if all([self.check_containerColumns_conformity(),
                    self.check_containerSpacing_conformity(),
                    self.check_containerColumnWidth_conformity(),
                    self.check_containerRowHeight_conformity(),
                    self.check_containerMaximumRowHeight_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """elements methods"""
    def get_elements(self):
        """
            method used for get the elements of the container

                return:
                    dict ({name: GraphicElement})
        """
        if self._elements is None:
            self._elements = {}

        # copy: only add_element and remove_element change the content
        return self._elements.copy()

    def get_element(self, name: str):
        """
            method used for get an element of the container, or of the containers that it contains

                return:
                    GraphicElement (None if the name is unknown)
        """
        foundElement = self.get_elements().get(name)

        for element in self.get_elements().values():
            if foundElement is None and isinstance(element, GraphicContainer):
                foundElement = element.get_element(name)

        return foundElement

    def contains(self, element: GraphicElement):
        """
            method used for know if an element is in the container, or in the containers that it contains

                return:
                    bool
        """
        isContained = False

        for ownElement in self.get_elements().values():
            if ownElement is element or (isinstance(ownElement, GraphicContainer) and ownElement.contains(element)):
                isContained = True

        return isContained

    def add_element(self, element: GraphicElement):
        """
            method used for add an element at the end of the container, it is shown immediately if the container is shown

                return:
                    bool (False if the class is locked, if the element has no name or if the name is already used)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(element, GraphicElement):
            # a container never contains itself, even through another container: its drawing would never end
            containsItself = element is self or (isinstance(element, GraphicContainer) and element.contains(self))

            if containsItself == False and element.elementName != "" and element.elementName not in self.get_elements():
                self._elements[element.elementName] = element

                if self._widget is not None:
                    element.create_widget(self.get_content_widget())

                self.update_update_informations()
                self.place_elements()
                success = True

        return success

    def remove_element(self, name: str):
        """
            method used for remove an element from the container

                return:
                    bool (False if the class is locked or if the name is unknown)
        """
        success = False

        if self.readOnly == False and name in self.get_elements():
            self._elements.pop(name).remove_widget()
            self.update_update_informations()
            self.place_elements()
            success = True

        return success

    def replace_elements(self, elements: list):
        """
            method used for replace all the elements together: they are placed only one time, it is faster than add_element for a long list
            (an element which is in the old and in the new list stays in the window)

                return:
                    bool (False if the class is locked or if an element is not conform: the container does not change)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(elements, list):
            newElements = {}
            elementsAreConform = True

            for element in elements:
                if self.check_attribute_type_conformity(element, GraphicElement) == False:
                    elementsAreConform = False
                elif element is self or (isinstance(element, GraphicContainer) and element.contains(self)):
                    elementsAreConform = False
                elif element.elementName == "" or element.elementName in newElements:
                    elementsAreConform = False
                else:
                    newElements[element.elementName] = element

            if elementsAreConform:
                for name, oldElement in self.get_elements().items():
                    if newElements.get(name) is not oldElement:
                        oldElement.remove_widget()

                self._elements = newElements

                if self._widget is not None:
                    for element in newElements.values():
                        if element.get_widget() is None:
                            element.create_widget(self.get_content_widget())

                self.update_update_informations()
                self.place_elements()
                success = True

        return success

    @staticmethod
    def change_element(element: GraphicElement, attributeName: str, value):
        """
            method used for change an attribute of an element only if it is different: a useless change would draw it again

                return:
                    bool (True if the element changed)
        """
        isChanged = False

        if element is not None and (getattr(element, attributeName) != value or type(getattr(element, attributeName)) is not type(value)):
            setattr(element, attributeName, value)
            isChanged = True

        return isChanged

    def set_return_method(self, returnMethod):
        """
            method used for choose the method called when the user presses the key Enter in a field of the container, it receives nothing
            (the fields are added before: it is often the method of the main button)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if callable(returnMethod):
            for field in self.get_text_inputs():
                field.set_return_method(lambda element: self.receive_return(element, returnMethod))

            success = True

        return success

    def get_text_inputs(self):
        """
            method used for get the fields of the container where the user writes a text

                return:
                    list (of TextInput)
        """
        return [element for element in self.get_elements().values() if isinstance(element, GraphicElement.get_element_class("TextInput"))]

    def receive_return(self, element: GraphicElement, returnMethod):
        """
            method called when the user presses the key Enter in a field: an other field still empty receives the keyboard, else the method is called

                return:
                    None
        """
        emptyFields = [field for field in self.get_text_inputs() if field is not element and field.inputValue == ""]

        if emptyFields != [] and element.inputValue != "":
            emptyFields[0].give_focus()
        else:
            returnMethod()

    """place methods"""
    def get_content_area(self, width, height):
        """
            method used for get the area of the elements, written again by the daughters which have a title or a border

                return:
                    tuple
        """
        return (0, 0, width, height)

    def get_columns_count(self, width):
        """
            method used for know how many columns can be used in a width

                return:
                    int (from 1 to containerColumns, 0 if the container has no columns)
        """
        columnsCount = self.containerColumns
        columnWidth = GraphicElement.scale(self.containerColumnWidth)
        spacing = GraphicElement.scale(self.containerSpacing)

        while columnsCount > 1 and (width + spacing) / columnsCount - spacing < columnWidth:
            columnsCount -= 1

        return columnsCount

    def get_cells(self, columnsCount: int, columnWidth=0):
        """
            method used for calculate the column and the row of each visible element: each one takes the first free place
            (columnWidth: in pixels, with the space after the column; some elements need more rows when they are narrow, see get_rows_count)

                return:
                    dict ({name: (column, row, columns, rows)})
        """
        cells = self.place_cells(columnsCount, columnWidth, {})
        usedCells = {(column + x, row + y) for column, row, columns, rows in cells.values() for x in range(columns) for y in range(rows)}
        widerColumns = {}

        # fewer columns than wanted: the elements become wider, to not leave a hole on their right
        if columnsCount < self.containerColumns:
            for name, (column, row, columns, rows) in cells.items():
                while column + columns < columnsCount and usedCells.isdisjoint({(column + columns, row + y) for y in range(rows)}):
                    usedCells.update({(column + columns, row + y) for y in range(rows)})
                    columns += 1
                    widerColumns[name] = columns

        # a wider element can need fewer rows: all the elements are placed again
        if widerColumns != {}:
            cells = self.place_cells(columnsCount, columnWidth, widerColumns)

        return cells

    def place_cells(self, columnsCount: int, columnWidth, widerColumns: dict):
        """
            method used by get_cells for place the visible elements one after the other
            (widerColumns: {name of an element: number of columns}, only the ones which do not use their elementColumns)

                return:
                    dict ({name: (column, row, columns, rows)})
        """
        cells = {}
        usedCells = set()
        firstPosition = 0

        for name, element in self.get_elements().items():
            if element.elementIsVisible and columnsCount > 0:
                # a too large element takes all the columns
                columns = widerColumns.get(name, min(element.elementColumns, columnsCount))
                rows = self.get_element_rows(element, max(0, columns * columnWidth - GraphicElement.scale(self.containerSpacing)))

                # a wide element begins a new section: the next ones are never placed above it
                if self.keepsSections and columns == columnsCount:
                    firstPosition = max([row + 1 for column, row in usedCells], default=0) * columnsCount

                position = firstPosition

                while name not in cells:
                    column = position % columnsCount
                    row = position // columnsCount
                    neededCells = {(column + x, row + y) for x in range(columns) for y in range(rows)}

                    if column + columns <= columnsCount and neededCells.isdisjoint(usedCells):
                        cells[name] = (column, row, columns, rows)
                        usedCells.update(neededCells)

                    position += 1

        return cells

    def get_element_rows(self, element: GraphicElement, width):
        """
            method used for know how many rows an element needs: the spaces between its rows are also used by the element

                return:
                    int
        """
        rowHeight = GraphicElement.scale(self.containerRowHeight)
        spacing = GraphicElement.scale(self.containerSpacing)
        rows = element.get_rows_count(width, rowHeight)

        # one row less is enough if the spaces give the missing height (the last numbers are for the rounding of python)
        while rowHeight > 0 and rows > 1 and element.get_rows_count(width, rowHeight + spacing * (rows - 2) / (rows - 1) + 0.001) < rows:
            rows -= 1

        return rows

    def place_elements(self):
        """
            method used for place all the elements, called when the size or the content changes

                return:
                    None
        """
        contentWidget = self.get_content_widget()

        if self.containerColumns > 0 and contentWidget is not None:
            spacing = GraphicElement.scale(self.containerSpacing)
            width, height = self.get_content_size()
            left, top, contentWidth, contentHeight = self.get_content_area(width, height)
            columnsCount = self.get_columns_count(contentWidth)
            cells = self.get_cells(columnsCount, (contentWidth + spacing) / columnsCount)
            rowCount = max([row + rows for column, row, columns, rows in cells.values()], default=1)
            cellWidth = (contentWidth + spacing) / columnsCount
            cellHeight = max((contentHeight + spacing) / rowCount, GraphicElement.scale(self.containerRowHeight) + spacing)

            if self.containerMaximumRowHeight > 0:
                cellHeight = min(cellHeight, GraphicElement.scale(self.containerMaximumRowHeight) + spacing)

            self.set_content_height(height - contentHeight + rowCount * cellHeight - spacing)

            for name, (column, row, columns, rows) in cells.items():
                self._elements[name].move_widget((left + column * cellWidth, top + row * cellHeight, max(0, columns * cellWidth - spacing), max(0, rows * cellHeight - spacing)))

    def get_content_widget(self):
        """
            method used for get the widget which contains the elements

                return:
                    QtDrawnWidget (None if the container is not shown)
        """
        return self._widget

    def get_content_size(self):
        """
            method used for get the size where the elements are placed

                return:
                    tuple (width, height)
        """
        return QtTool.get_widget_size(self._widget)

    def set_content_height(self, height):
        """
            method used by place_elements for give the height needed by the elements: only a window can be higher than its screen, see GraphicWindow

                return:
                    None
        """
        pass

    """widget methods"""
    def create_widget(self, parentWidget=None):
        """
            method used for show the container, then all its elements

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        widget = GraphicElement.create_widget(self, parentWidget)

        if widget is not None:
            for element in self.get_elements().values():
                element.create_widget(self.get_content_widget())

            self.place_elements()

        return widget

    def remove_widget(self):
        """
            method used for remove the container and its elements from the window

                return:
                    bool (False if the container has no widget)
        """
        for element in self.get_elements().values():
            element.remove_widget()

        return GraphicElement.remove_widget(self)

    def on_resize(self, width, height):
        """
            method called when the size changes: the elements are placed again

                return:
                    None
        """
        self.place_elements()

    def redraw_all(self):
        """
            method used for place and draw again the container and all its elements (example: after a change of theme)

                return:
                    None
        """
        self.redraw()

        for element in self.get_elements().values():
            if isinstance(element, GraphicContainer):
                element.redraw_all()
            else:
                element.on_resize(*QtTool.get_widget_size(element.get_widget()))
                element.update_widget()

        self.place_elements()

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for create again the elements of the container, called by __init_from_dict__
            (only the graphic elements known by the registry are accepted: a received description never executes another class)

                return:
                    bool
        """
        elements = {}

        for elementData in data["containerElements"]:
            element = GraphicElement.get_class_registry().create_instance_from_dict(elementData, awaitedClass=GraphicElement)

            if element is None or element.elementName in ["", *elements.keys()]:
                raise ValueError("containerElements contains an element which is not conform")

            elements[element.elementName] = element

        for oldElement in self.get_elements().values():
            oldElement.remove_widget()

        self._elements = elements

        if self._widget is not None:
            for element in elements.values():
                element.create_widget(self.get_content_widget())

            self.place_elements()

        return True

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in ["containerColumns", "containerSpacing", "containerColumnWidth", "containerRowHeight", "containerMaximumRowHeight"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicElement.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = GraphicElement.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'containerColumns': self.containerColumns,
                    'containerSpacing': self.containerSpacing,
                    'containerColumnWidth': self.containerColumnWidth,
                    'containerRowHeight': self.containerRowHeight,
                    'containerMaximumRowHeight': self.containerMaximumRowHeight,
                    'containerElements': [element.to_dict() for element in self.get_elements().values()]
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.containerColumns = data['containerColumns']
                    self.containerSpacing = data['containerSpacing']
                    self.containerColumnWidth = data['containerColumnWidth']
                    self.containerRowHeight = data['containerRowHeight']
                    self.containerMaximumRowHeight = data['containerMaximumRowHeight']

                    if GraphicElement.from_dict(self, data):
                        # last: the old elements are removed only if all the rest is conform
                        success = self.restore_informations(data)

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{GraphicElement.__str__(self)}\
                containerColumns: {self.containerColumns}\n\
                containerSpacing: {self.containerSpacing}\n\
                containerColumnWidth: {self.containerColumnWidth}\n\
                containerRowHeight: {self.containerRowHeight}\n\
                containerMaximumRowHeight: {self.containerMaximumRowHeight}\n\
                containerElements: {list(self.get_elements())}\n")
        else:
            return NOT_CONFORM_TEXT
