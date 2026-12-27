"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.networkClientAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientAccessDenied
    target = NetworkClientTarget()
