"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolNotConform
    target = ProtocolTarget()