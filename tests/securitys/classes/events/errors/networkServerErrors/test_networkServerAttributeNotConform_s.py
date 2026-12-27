"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerAttributeNotConform
    target = NetworkServerTarget()
