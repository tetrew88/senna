"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileCreated
    target = JsonFileTarget()
