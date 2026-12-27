"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.networkServerClientRefused import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerClientRefused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerClientRefused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerClientRefused
    target = NetworkServerTarget()
