"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerInactiveError
    target = NetworkServerTarget()
