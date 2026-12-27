"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerActiveError
    target = NetworkServerTarget()
