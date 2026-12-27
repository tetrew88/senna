"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageExtraDataUpdated
    target = MessageTarget()
