"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileUpdated
    target = JsonFileTarget()
