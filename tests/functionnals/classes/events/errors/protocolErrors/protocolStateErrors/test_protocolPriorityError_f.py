"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolPriorityError
    target = ProtocolTarget()