"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageSourceNameUpdated
    target = MessageTarget()
