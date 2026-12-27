"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileActivated
    target = JsonFileTarget()
