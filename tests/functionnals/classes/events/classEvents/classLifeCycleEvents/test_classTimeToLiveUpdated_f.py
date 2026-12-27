"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassTimeToLiveUpdated
    target = MainClassTarget()
