"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_personTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonTimeToLiveResetted
    target = PersonTarget()
