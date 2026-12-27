"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.networkServerAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerAccessError
    target = NetworkServerTarget()
