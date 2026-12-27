"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_classTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassTimeToLiveResetted
    target = MainClassTarget()
