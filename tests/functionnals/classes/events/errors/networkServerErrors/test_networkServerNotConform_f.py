"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerNotConform
    target = NetworkServerTarget()
