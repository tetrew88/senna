"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileLoaded
    target = JsonFileTarget()
