"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDescriptionUpdated
    target = ProtocolTarget()