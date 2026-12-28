"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationStopped
    target = ApplicationTarget()
