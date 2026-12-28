"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationRestarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationRestarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationRestarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationRestarted
    target = ApplicationTarget()
