"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileTimeToLiveResetted
    target = JsonFileTarget()
