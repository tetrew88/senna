"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFilePriorityChanged
    target = JsonFileTarget()
