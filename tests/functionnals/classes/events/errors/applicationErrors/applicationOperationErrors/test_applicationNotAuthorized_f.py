"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationNotAuthorized import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationNotAuthorized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationNotAuthorized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationNotAuthorized
    target = ApplicationTarget()
