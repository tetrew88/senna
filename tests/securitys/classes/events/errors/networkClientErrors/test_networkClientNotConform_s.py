"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientNotConform
    target = NetworkClientTarget()
