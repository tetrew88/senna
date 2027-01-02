"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.graphicThemeStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeStorageError
    target = GraphicThemeTarget()
    mothers = (ClassStorageError, GraphicThemeError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "graphicThemeStorageError",
        "event": "graphic theme storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of graphic theme storage error",
        "classDescription": "class contained all basic information/functinality of all graphic theme storage error of the core"
    }
