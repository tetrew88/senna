"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationNotFound
    target = ApplicationTarget()
