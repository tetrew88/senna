"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolLockedError
    target = ProtocolTarget()