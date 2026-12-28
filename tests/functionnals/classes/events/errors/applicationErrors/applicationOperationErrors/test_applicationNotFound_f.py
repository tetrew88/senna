"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationNotFound
    target = ApplicationTarget()
