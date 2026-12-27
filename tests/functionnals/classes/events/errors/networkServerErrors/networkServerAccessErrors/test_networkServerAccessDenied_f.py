"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.networkServerAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerAccessDenied
    target = NetworkServerTarget()
