"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessTimeToLiveResetted
    target = PersonAccessTarget()
