"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationNotAuthorized import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationNotAuthorized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationNotAuthorized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationNotAuthorized
    target = ApplicationTarget()
