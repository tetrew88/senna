"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.networkServerClientRefused import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerClientRefused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerClientRefused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerClientRefused
    target = NetworkServerTarget()
