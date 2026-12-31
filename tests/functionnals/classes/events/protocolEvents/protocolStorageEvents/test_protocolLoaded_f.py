"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolLoaded
    target = ProtocolTarget()