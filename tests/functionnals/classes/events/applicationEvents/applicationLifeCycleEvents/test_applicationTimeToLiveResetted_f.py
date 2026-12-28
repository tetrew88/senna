"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationTimeToLiveResetted
    target = ApplicationTarget()
