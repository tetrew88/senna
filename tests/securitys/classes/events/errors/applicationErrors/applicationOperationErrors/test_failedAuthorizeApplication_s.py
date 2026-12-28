"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedAuthorizeApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAuthorizeApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAuthorizeApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAuthorizeApplication
    target = ApplicationTarget()
