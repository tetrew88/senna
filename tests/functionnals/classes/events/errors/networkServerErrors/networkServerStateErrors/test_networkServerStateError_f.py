"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerStateError
    target = NetworkServerTarget()
