"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.networkServerLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerLifeCycleError
    target = NetworkServerTarget()
