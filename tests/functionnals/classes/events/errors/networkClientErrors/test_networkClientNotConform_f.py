"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientNotConform
    target = NetworkClientTarget()
