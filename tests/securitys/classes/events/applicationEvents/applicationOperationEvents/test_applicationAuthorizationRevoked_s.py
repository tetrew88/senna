"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationAuthorizationRevoked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationAuthorizationRevoked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationAuthorizationRevoked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationAuthorizationRevoked
    target = ApplicationTarget()
