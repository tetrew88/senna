"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.networkServerLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerLifeCycleError
    target = NetworkServerTarget()
