"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationAuthorized import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationAuthorized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationAuthorized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationAuthorized
    target = ApplicationTarget()
