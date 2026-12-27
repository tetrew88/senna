"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_classTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassTimeToLiveResetted
    target = MainClassTarget()
