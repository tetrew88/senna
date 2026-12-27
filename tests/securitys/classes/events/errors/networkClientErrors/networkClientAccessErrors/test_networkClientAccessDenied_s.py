"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.networkClientAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientAccessDenied
    target = NetworkClientTarget()
