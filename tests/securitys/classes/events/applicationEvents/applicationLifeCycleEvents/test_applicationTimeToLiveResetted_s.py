"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationTimeToLiveResetted
    target = ApplicationTarget()
