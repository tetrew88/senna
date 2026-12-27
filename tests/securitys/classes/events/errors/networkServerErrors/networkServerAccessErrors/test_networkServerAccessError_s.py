"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.networkServerAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerAccessError
    target = NetworkServerTarget()
