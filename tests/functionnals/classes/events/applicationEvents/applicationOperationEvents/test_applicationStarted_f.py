"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationStarted
    target = ApplicationTarget()
