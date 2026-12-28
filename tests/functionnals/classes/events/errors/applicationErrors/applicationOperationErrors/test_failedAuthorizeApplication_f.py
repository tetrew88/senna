"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedAuthorizeApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAuthorizeApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAuthorizeApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAuthorizeApplication
    target = ApplicationTarget()
