"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerError
    target = NetworkServerTarget()
