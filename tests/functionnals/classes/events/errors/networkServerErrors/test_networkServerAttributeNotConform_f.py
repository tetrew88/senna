"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerAttributeNotConform
    target = NetworkServerTarget()
