"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationRemoved
    target = ApplicationTarget()
