"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientAttributeNotConform
    target = ServerClientTarget()
