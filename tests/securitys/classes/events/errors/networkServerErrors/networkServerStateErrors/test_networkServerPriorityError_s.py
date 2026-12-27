"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerPriorityError
    target = NetworkServerTarget()
