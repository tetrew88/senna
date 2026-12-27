"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerNotConform
    target = NetworkServerTarget()
