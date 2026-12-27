"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientAttributeNotConform
    target = NetworkClientTarget()
