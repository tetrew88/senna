"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationDiscovered import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationDiscovered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationDiscovered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationDiscovered
    target = ApplicationTarget()
