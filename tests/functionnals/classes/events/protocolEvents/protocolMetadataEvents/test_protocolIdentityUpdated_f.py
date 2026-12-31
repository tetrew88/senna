"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolIdentityUpdated
    target = ProtocolTarget()