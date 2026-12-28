"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationAuthorizationRevoked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationAuthorizationRevoked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationAuthorizationRevoked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationAuthorizationRevoked
    target = ApplicationTarget()
