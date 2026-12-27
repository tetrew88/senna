"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientAttributeNotConform
    target = ServerClientTarget()
