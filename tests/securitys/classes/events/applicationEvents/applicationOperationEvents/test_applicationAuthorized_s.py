"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationAuthorized import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationAuthorized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationAuthorized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationAuthorized
    target = ApplicationTarget()
