"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageIdentityUpdated
    target = MessageTarget()
