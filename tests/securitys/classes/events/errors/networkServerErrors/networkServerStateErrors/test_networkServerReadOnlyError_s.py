"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerReadOnlyError
    target = NetworkServerTarget()
